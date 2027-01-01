#!/usr/bin/env python3
"""panel/preview.png: what the LED panel shows, as little lamps.   python3 tools/build_panel_preview.py   (Pillow)"""
import os,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,R+'/panel')
import zanypanel as Z
from PIL import Image,ImageDraw
art=Z.Art();K=6
def gif(n,k):
    g=Image.open(R+'/panel/gifs/%s.gif'%n);g.seek(int(g.n_frames*k));return g.convert('RGB')
def view(**v):return Image.frombytes('RGB',(96,16),Z.paint(art,v))
L=[gif('logo',.45),gif('studio',.7),gif('start',.05),view(t='clock',at=1798830000),gif('boss',.1),view(t='bar',s='MEAN MOWER',r='98%',v=.62,c='red',cs='white'),view(t='lines',a='EMILY',b='WINS!',ca='blue',face='emily'),
   view(t='score',p=[['P5',12,'orange'],['P3',9,'gold'],['P1',22,'red'],['P2',3,'blue'],['P4',17,'green'],['P6',8,'violet']]),gif('gate',.3),gif('cobalt',.5),gif('jukebox',.4),gif('winner',.3)]
s=Image.new('RGB',(2*(96*K+16)+16,(len(L)+1)//2*(16*K+16)+16),(34,34,40));d=ImageDraw.Draw(s)
for i,p in enumerate(L):
    X,Y=16+i%2*(96*K+16),16+i//2*(16*K+16);d.rectangle((X-3,Y-3,X+96*K+2,Y+16*K+2),fill=(8,8,10))
    for y in range(16):
        for x in range(96):c=p.getpixel((x,y));d.ellipse((X+x*K+.5,Y+y*K+.5,X+x*K+K-1.5,Y+y*K+K-1.5),fill=c if any(c) else (20,20,24))
s.save(R+'/panel/preview.png',optimize=True);print(s.size,os.path.getsize(R+'/panel/preview.png'))
