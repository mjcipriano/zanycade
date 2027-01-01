"""sheets of pictures with rulers, so that somebody can say where the character is: sheet.py OUTDIR NAMES.json [columns rows]"""
import json,hashlib,sys,os
from PIL import Image,ImageDraw,ImageFont
from where import W
nm=lambda b:hashlib.sha1(b.encode()).hexdigest()[:12]
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12)
def load(b):
    im=Image.open(W+'snap/'+nm(b)+'.png').convert('RGB')
    if im.width>400 or im.height>400:im=im.resize((round(im.width/2),round(im.height/2)),Image.BOX)      # 640x480: in halves
    return im
def cell(b,i,w,h):
    im=load(b);k=min((w-34)/im.width,(h-44)/im.height);k=2 if k>=2 else k;p=im.resize((round(im.width*k),round(im.height*k)),Image.NEAREST if k==2 else Image.LANCZOS);c=Image.new('RGB',(w,h),(24,24,30));d=ImageDraw.Draw(c,'RGBA');d.text((4,2),'#%d  %s'%(i,b[:52]),font=F,fill=(255,230,80));c.paste(p,(30,36));d=ImageDraw.Draw(c,'RGBA')
    for x in range(0,im.width,8):
        X=30+x*k;big=x%32==0;d.line((X,36-(9 if big else 4),X,36),fill=(255,255,255))
        if big:d.text((X+2,20),str(x),font=f,fill=(190,230,255));d.line((X,36,X,36+im.height*k),fill=(255,255,255,46))
    for y in range(0,im.height,8):
        Y=36+y*k;big=y%32==0;d.line((30-(9 if big else 4),Y,30,Y),fill=(255,255,255))
        if big:d.text((1,Y),str(y),font=f,fill=(190,230,255));d.line((30,Y,30+im.width*k,Y),fill=(255,255,255,46))
    return c
def sheets(names,out,cols,rows,size):
    os.makedirs(out,exist_ok=True);n=cols*rows;w,h=size
    for s in range(0,len(names),n):
        I=Image.new('RGB',(cols*w,rows*h))
        for j,(i,b) in enumerate(names[s:s+n]):I.paste(cell(b,i,w-4,h-4),(j%cols*w,j//cols*h))
        I.save(out+'/s%03d.png'%(s//n))
if __name__=='__main__':
    G=list(json.load(open(W+'match.json')));import random;random.seed(2);P=random.sample(range(len(G)),12);sheets([(i,G[i]) for i in P],'pilot',4,3,(600,500))
