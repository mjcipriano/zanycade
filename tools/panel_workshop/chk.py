#!/usr/bin/env python3
"""chk.py FILE.txt [PREVIEW.png]   checks drawings and shows them as the panel does"""
import sys,json,re
from where import W
import panel_icons as Q
from PIL import Image,ImageDraw
P={x['id']:x for x in json.load(open(W+'plan.json'))};OWN=Q.icons()
def read(f):
    out={};bad=[];cur=None
    for n,l in enumerate(open(f),1):
        l=l.rstrip()
        if not l.strip():continue
        m=re.match(r'^#(\d+)(\|?)\s*(=\s*(\w+))?',l)
        if m:
            i=int(m.group(1));cur=None
            if i not in P:bad.append('line %d: there is no game #%d'%(n,i));continue
            if i in out:bad.append('#%d is there twice'%i)
            if m.group(4):
                if m.group(4) not in OWN:bad.append('#%d: no ready-made icon %r'%(i,m.group(4)));continue
                out[i]=OWN[m.group(4)]
            else:cur=(i,bool(m.group(2)));out[i]=[]
        elif cur:
            if set(l)-set(Q.PAL)-{'.'}:bad.append('#%d line %d: unknown letters %s'%(cur[0],n,sorted(set(l)-set(Q.PAL)-{'.'})))
            out[cur[0]].append((l+l[::-1]) if cur[1] else l)
        else:bad.append('line %d belongs to nothing: %r'%(n,l[:30]))
    for i,r in list(out.items()):
        if not r:bad.append('#%d is empty'%i);del out[i];continue
        w=max(map(len,r));r=[x+'.'*(w-len(x)) for x in r]
        while r and set(r[0])<={'.'}:r.pop(0)
        while r and set(r[-1])<={'.'}:r.pop()
        if not r:bad.append('#%d is empty'%i);del out[i];continue
        a=min(len(x)-len(x.lstrip('.')) for x in r if x.strip('.'));b=max(len(x.rstrip('.')) for x in r);r=[x[a:b] for x in r];out[i]=r
        lit=sum(c not in '.k' for x in r for c in x)
        if len(r)>16:bad.append('#%d is %d high, 16 is the most'%(i,len(r)))
        if b-a>20:bad.append('#%d is %d wide, 20 is the most'%(i,b-a))
        if lit<28:bad.append('#%d has only %d lamps lit'%(i,lit))
    return out,bad
def preview(D,f,cols=10,K=7):
    L=sorted(D.items());s=Image.new('RGB',(cols*21*K,(len(L)+cols-1)//cols*(17*K+14)),(46,46,54));d=ImageDraw.Draw(s)
    for n,(i,r) in enumerate(L):
        X,Y=n%cols*21*K,n//cols*(17*K+14);d.text((X+2,Y+1),('#%d %s'%(i,P[i]['name']))[:23],fill=(255,230,90));s.paste((0,0,0),(X+2,Y+13,X+20*K+2,Y+13+16*K));o=(16-len(r))//2
        for y,l in enumerate(r[:16]):
            for x,c in enumerate(l[:20]):
                if c!='.':s.paste(Q.PAL[c],(X+2+x*K,Y+13+(y+o)*K,X+1+x*K+K,Y+12+(y+o)*K+K))
    s.save(f)
if __name__=='__main__':
    D,bad=read(sys.argv[1]);print(len(D),'drawings');print('\n'.join(bad) if bad else 'no mistakes in the form')
    if len(sys.argv)>2:preview(D,sys.argv[2]);print('look at',sys.argv[2])
