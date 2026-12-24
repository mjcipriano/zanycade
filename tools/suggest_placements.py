#!/usr/bin/env python3
"""Suggest a sidebar rectangle for each bezel; every suggestion still needs visual review.

Finds the opaque strips beside the transparent game area and scores each possible
sidebar position by fine detail (text, logos, characters). Lower cost is emptier art.
"""
from pathlib import Path
import argparse,json
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageChops,ImageFilter

CELL=10;W,H=1920//CELL,1080//CELL
PANEL=(210,290)
def cells(im):return list(im.resize((W,H),Image.BOX).getdata())
def integral(v):
    s=[[0]*(W+1) for _ in range(H+1)]
    for y in range(H):
        row=0
        for x in range(W):
            row+=v[y*W+x];s[y+1][x+1]=s[y][x+1]+row
    return s
def area(s,x,y,w,h):
    a,b,c,d=x//CELL,y//CELL,-(-(x+w)//CELL),-(-(y+h)//CELL)
    return s[d][c]-s[b][c]-s[d][a]+s[b][a],(c-a)*(d-b)
def strips(alpha):
    """Opaque column ranges left and right of the game area, measured over the middle rows."""
    cols=[0]*W
    for y in range(H//5,H*4//5):
        for x in range(W):cols[x]+=alpha[y*W+x]>=250
    n=H*4//5-H//5;solid=[c>=n*.97 for c in cols];mid=W//2
    l=0
    while l<mid and solid[l]:l+=1
    r=W
    while r>mid and solid[r-1]:r-=1
    return [(0,l*CELL),(r*CELL,1920)]
def text_blocks(words):
    """Nearby OCR words form a block; single stray words (often logos misread) count less."""
    words=[w for w in words if w[2]>8 and 7<=w[3]<=130];blocks=[]
    for x,y,w,h,_ in words:
        n=sum(abs(y-b)<90 and abs(x+w/2-a-c/2)<170 for a,b,c,d,_ in words)
        blocks.append((x-6,y-6,w+12,h+12,min(n,6)))
    return blocks
def suggest(path,words=()):
    im=Image.open(path)
    if im.size!=(1920,1080):return {'error':'size %dx%d'%im.size}
    im=im.convert('RGBA');alpha=cells(im.getchannel('A'))
    bg=Image.new('RGBA',im.size,(0,0,0,255));bg.alpha_composite(im);g=bg.convert('L')
    fine=ImageChops.difference(g,g.filter(ImageFilter.GaussianBlur(3)))
    v=[min(x,40) for x in cells(fine.point(lambda p:min(255,p*4)))]
    hot=integral([x>=16 for x in v]);detail=integral(v);solid=integral([a<250 for a in alpha])
    blocks=text_blocks(words)
    out=[]
    for a,b in strips(alpha):
        w=b-a
        if w<130:continue
        sizes=[(210,290,'panel')] if w>=218 else [(max(180,w-8),round(max(180,w-8)*290/210),'panel')] if w>=188 else [(w-8,300,'compact')]
        for pw,ph,style in sizes:
            edge_x=8 if a==0 else 1920-8-pw;xs=[edge_x] if w<300 else [edge_x,(a+b-pw)//2]
            for x in xs:
                if x<a or x+pw>b:continue
                for y in range(10,1080-ph-9,10):
                    n,c=area(solid,x,y,pw,ph)
                    if n:continue
                    t,c=area(hot,x,y,pw,ph);d,_=area(detail,x,y,pw,ph)
                    edge=0 if 60<=y<=800-ph else 1
                    hits=sum(k for X,Y,PW,PH,k in blocks if x<X+PW and X<x+pw and y<Y+PH and Y<y+ph)
                    outer=0 if x==edge_x else 5
                    out.append((round(d/c+30*t/c+edge*.6+outer+min(hits,20)*4+abs(y-330)*.002,2),[x,y,pw,ph],style))
    if not out:return {'error':'no strip','strips':strips(alpha)}
    out.sort(key=lambda o:o[0]);best=[out[0]]
    for o in out:   # keep alternatives that differ clearly
        if all(abs(o[1][1]-q[1][1])>150 or abs(o[1][0]-q[1][0])>400 for q in best):best.append(o)
        if len(best)==4:break
    return {'strips':strips(alpha),'options':[{'cost':c,'sidebar':r,'style':s} for c,r,s in best]}
def one(a):
    p,words=a
    try:return p,suggest(p,words)
    except Exception as e:return p,{'error':repr(e)}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('images',type=Path,help='Text file with one PNG path per line');p.add_argument('output',type=Path);p.add_argument('--ocr',type=Path,help='Directory of OCR results {path, words:[x,y,w,h,text]}');p.add_argument('--jobs',type=int,default=4);a=p.parse_args()
    paths=a.images.read_text().splitlines();words={}
    if a.ocr:
        for f in a.ocr.glob('*.json'):
            o=json.loads(f.read_text());words[o['path']]=o['words']
    with ProcessPoolExecutor(a.jobs) as ex:res=dict(ex.map(one,[(q,words.get(q,())) for q in paths],chunksize=8))
    a.output.write_text(json.dumps(res,indent=1)+'\n');print(len(res),'images',sum('error' in r for r in res.values()),'without a suggestion')
