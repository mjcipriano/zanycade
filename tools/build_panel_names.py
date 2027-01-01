#!/usr/bin/env python3
"""panel/names.png: systems and games as the panel shows them while somebody browses.   python3 tools/build_panel_names.py   (Pillow)"""
import os,sys,tempfile
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,R+'/panel');os.environ['PANEL_KEEP']=tempfile.mkdtemp()+'/s'
import zanypanel as Z
from PIL import Image,ImageDraw
art=Z.Art();d=Z.Desk(art);K=4
L=[('system','arcade','Arcade'),('system','nes',''),('system','snes','Super Nintendo'),('system','genesis','Sega Genesis'),('system','gb','Game Boy'),('system','psx','PlayStation'),('system','atari2600','Atari 2600'),('system','neogeo','Neo Geo'),
 ('game','','Pac-Man','1980','Namco'),('game','','Galaga','1981','Namco'),('game','','Donkey Kong','1981','Nintendo'),('game','','Space Invaders','1978','Taito'),('game','','Frogger','1981','Konami'),('game','','Bubble Bobble','1986','Taito'),('game','','Street Fighter II : The World Warrior','1991','Capcom'),('game','','The Simpsons','1991','Konami'),('game','','1942','1984','Capcom'),('game','','Dig Dug','1982','Namco'),('game','','Ghouls\'n Ghosts','1988','Capcom'),('game','','Burger Time','1982','Data East'),('game','','Pole Position','1982','Namco')]
s=Image.new('RGB',(3*(96*K+12)+12,(len(L)+2)//3*(16*K+12)+12),(34,34,40));D=ImageDraw.Draw(s)
for i,w in enumerate(L):
    p=Image.frombytes('RGB',(96,16),Z.paint(art,d.browse(list(w))[0]));X,Y=12+i%3*(96*K+12),12+i//3*(16*K+12);D.rectangle((X-2,Y-2,X+96*K+1,Y+16*K+1),fill=(8,8,10))
    for y in range(16):
        for x in range(96):
            c=p.getpixel((x,y))
            if any(c):D.rectangle((X+x*K,Y+y*K,X+x*K+K-2,Y+y*K+K-2),fill=c)
s.save(R+'/panel/names.png',optimize=True);print(s.size,os.path.getsize(R+'/panel/names.png'))
