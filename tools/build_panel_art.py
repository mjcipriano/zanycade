#!/usr/bin/env python3
"""Everything the LED panel (96x16) shows that is painted beforehand: two fonts, faces, and animations the panel stores and plays by itself.
  build_panel_art.py [FACES.png] [PREVIEW_DIR]     needs Pillow; writes panel/fonts.json, panel/gifs/*.gif and panel/gifs/index.json
FACES.png: ten square faces side by side (arcade-game-pack, common/tune-tools/phone/parts/faces.png). Lettering: Lilita One (OFL) and the
public-domain X11 font 5x7. A name on the panel has at most 8 signs and carries three of its content, so a changed animation is sent anew and the old one goes."""
import hashlib,json,math,os,random,sys
from PIL import Image,ImageEnhance,ImageDraw,ImageFont,PcfFontFile
import gzip,io
W,H=96,16;ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/panel/';FONT=os.environ.get('LILITA') or os.path.expanduser('~/zanycade-investigation/worktrees/sing/games/love2d/zany-party/tools/fonts/LilitaOne-Regular.ttf')
NAMES=['dot','dottie','emily','robot','zip','kaboom','luma','brr','sparky','gizmo']
RED,ORANGE,GOLD,LIME,CYAN,BLUE,VIOLET,PINK,WHITE=(255,48,64),(255,128,24),(255,208,32),(64,224,80),(32,200,255),(64,112,255),(176,80,255),(255,72,176),(255,255,255);RAIN=[RED,ORANGE,GOLD,LIME,CYAN,BLUE,VIOLET,PINK]
F={s:ImageFont.truetype(FONT,s) for s in(11,13,15,17)}
def new():im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im);d.fontmode='1';return im,d
def adv(c,s):return 4 if c=='!' else round(F[s].getlength(c))
def width(t,s=17,gap=0):return sum(adv(c,s) for c in t)+gap*(len(t)-1)
def bang(d,x,y,col,s):h={11:8,13:9,15:10,17:12}[s];a=round(y-h/2);d.rectangle((x+1,a,x+2,a+h-4),fill=col);d.rectangle((x+1,a+h-2,x+2,a+h-1),fill=col)   # the one of the typeface closes up at this size
def word(d,t,x,y,col,s=17,gap=0,dy=None):                       # letter by letter, whole pixels; col: a colour or a function of the letter's number
    x=round(x)
    for i,c in enumerate(t):
        q,yy=col(i) if callable(col) else col,y+(dy(i) if dy else 0)
        if c=='!':bang(d,x,yy,q,s)
        else:d.text((x,yy),c,font=F[s],fill=q,anchor='lm')
        x+=adv(c,s)+gap
def mid(d,t,col,s=17,y=7.5,gap=0,dy=None,x=48):word(d,t,x-width(t,s,gap)/2,y,col,s,gap,dy)
def mix(a,b,k):return tuple(round(p+(q-p)*k) for p,q in zip(a,b))
def pic(rows,pal):im=Image.new('RGBA',(len(rows[0]),len(rows)));[im.putpixel((x,y),pal[c]+(255,)) for y,r in enumerate(rows) for x,c in enumerate(r) if c in pal];return im
def put(im,p,x,y):im.paste(p,(round(x),round(y)),p)
ROBOT=['...5..5...','..444444..','.44444444.','4411441144','4411441144','4444444444','4422222244','.44444444.','..4.44.4..'];
def robot(c,eye=WHITE):return pic(ROBOT,{'5':c,'4':c,'1':eye,'2':(20,20,40)})
CUP=pic(['1111111111','1.111111.1','1.111111.1','.11111111.','..111111..','...1111...','....11....','...1111...','..111111..'],{'1':GOLD})
MIC=pic(['.222.','22222','22222','.222.','.333.','..3..','..3..','..3..','.333.'],{'2':(210,214,240),'3':(255,72,176)})
NOTE=pic(['...11','...11','...1.','...1.','.111.','1111.','.11..'],{'1':WHITE});NOTES=[pic(['...11','...11','...1.','...1.','.111.','1111.','.11..'],{'1':c}) for c in RAIN]
GEM=pic(['..111..','.12221.','1222221','.12221.','..121..','...1...'],{'1':CYAN,'2':(190,244,255)});MINE=pic(['...1...','.11111.','1122111','1121111','.11111.','...1...'],{'1':(150,150,190),'2':WHITE})
SWORD=pic(['......22','.....22.','....22..','1..22...','.122....','..1.....','.1.1....','1.......'],{'2':(214,230,255),'1':GOLD});SAFE=pic(['11111111','1......1','1..22..1','1.2..2.1','1.2..2.1','1..22..1','1......1','11111111'],{'1':(160,170,200),'2':GOLD})
CAKE=pic(['..3..3..3..','..2..2..2..','.111111111.','.4.4.4.4.4.','11111111111','11411411411','11111111111'],{'3':GOLD,'2':WHITE,'1':PINK,'4':WHITE});HAND=pic(['.1.1.1.','.1.1.11','1111111','1111111','.11111.','..111..'],{'1':(255,206,150)})
def border(d,t,cols,n=4):
    P=[(x,0) for x in range(W)]+[(W-1,y) for y in range(1,H)]+[(x,H-1) for x in range(W-2,-1,-1)]+[(0,y) for y in range(H-2,0,-1)]
    for i,p in enumerate(P):
        if (i+t)//2%n==0:d.point(p,cols[(i//8+t//6)%len(cols)])
class Paper:
    def __init__(s,n,seed,cols=RAIN):r=random.Random(seed);s.p=[(r.random()*W,r.random()*H*2,r.uniform(.25,.7),r.choice(cols),r.random()*6) for _ in range(n)];s.n=n
    def draw(s,d,t,T):
        for x,y,v,c,a in s.p:k=round(v*T/(H*2)) or 1;d.point(((x+1.5*math.sin(a+t*2*math.pi*2/T))%W,(y+k*H*2*t/T)%(H*2)-H*.5),c)
def burst(d,x,y,t,cols,seed,n=22):
    r=random.Random(seed)
    for _ in range(n):
        a,v=r.random()*6.283,r.uniform(.5,1.5);c=r.choice(cols);k=max(.35,1-t/16)
        if 0<=t<14:px,py=x+math.cos(a)*v*t*1.7,y+math.sin(a)*v*t*.75+t*t*.02;d.point((px,py),mix((0,0,0),c,k));d.point((px-math.cos(a)*1.2,py),mix((0,0,0),c,k*.6))
A={}
def anim(n):return lambda f:A.setdefault(f.__name__.strip('_'),(n,f))
LOGO='ZANYCADE';LW=[F[17].getlength(c) for c in LOGO];LG=(92-sum(LW))/7;LX=[2+sum(LW[:i])+LG*i for i in range(8)]
@anim(104)
def logo(im,d,t,T):
    for i,c in enumerate(LOGO):
        a=(t-i*2.2)/9;y=7.5+(0 if a>=1 else -22*(1-a)*abs(math.cos(a*math.pi*1.5)) if a>0 else -30)
        if 40<=t<92:y+=round(1.3*math.sin((t-40)*.4833+i*.8)*min(1,(t-40)/5,(91-t)/5))
        if t>=92:y+=(t-92)**1.7*(.35+.06*(i%3))
        d.text((round(LX[i]),y),c,font=F[17],fill=RAIN[(i+(t//3 if 40<=t<91 else 0))%8] if t<91 else RAIN[(i+30)%8],anchor='lm')
@anim(48)
def studio(im,d,t,T):
    k=min(1,t/10);put(im,robot(ORANGE,WHITE if t%24>1 else ORANGE),-11+13*k,4+(t//6%2));put(im,robot(CYAN,WHITE if (t+9)%24>1 else CYAN),97-13*k,4+((t//6+1)%2))
    if t>6:mid(d,'ZANYBOTS',lambda i:mix(ORANGE,CYAN,i/7),13,4,0)
    if t>14:n=min(7,(t-14)//2+1);small(d,'STUDIOS'[:n],28,8,WHITE)
@anim(32)
def start(im,d,t,T):border(d,t,[GOLD,RED]);t%16<11 and mid(d,'PRESS START',WHITE,13,8,0)
@anim(40)
def gate(im,d,t,T):
    for x in(0,84):d.rectangle((x,3,x+11,15),fill=(96,72,150));[d.rectangle((x+q,1,x+q+2,3),fill=(130,100,190)) for q in(0,5,9)];d.rectangle((x+3,8,x+8,15),fill=(40,24,70));d.point((x+5+t//5%2,11),GOLD)
    mid(d,'ZANY GATE',lambda i:GOLD if (i*3+t)%40>3 else WHITE,13,7.5)
@anim(40)
def wardens(im,d,t,T):
    for s in(0,1):put(im,SWORD if s==0 else SWORD.transpose(Image.FLIP_LEFT_RIGHT),1+s*86-(s*2-1)*(t%20<3),4)
    mid(d,'WARDENS',lambda i:mix(CYAN,VIOLET,.5+.5*math.sin(t*2*math.pi/T+i*.7)),15,7.5)
@anim(48)
def heist(im,d,t,T):
    put(im,SAFE,2,4);put(im,SAFE,86,4);x=48+44*math.sin(t*2*math.pi/T)
    mid(d,'POCKET HEIST',(110,110,40),11,8)
    b=Image.new('1',(W,H));ImageDraw.Draw(b).ellipse((x-13,-5,x+13,21),fill=1);l,e=new();mid(e,'POCKET HEIST',GOLD,11,8);im.paste(l,(0,0),Image.composite(l.convert('L').point(lambda v:255 if v else 0),Image.new('L',(W,H)),b))
@anim(48)
def cobalt(im,d,t,T):
    for x in range(W):y=14+math.sin(x*.35+t*2*math.pi*2/T)*.9;d.line((x,round(y),x,15),fill=(0,40,110))
    for i in range(7):q=(i*13+t)%48;d.point((8+i*13+round(math.sin(q*.4)),14-q//3),(90,190,255))
    put(im,MINE,1,4+round(math.sin(t*2*math.pi/T*2)));put(im,GEM,88,5+round(math.cos(t*2*math.pi/T*2)));mid(d,'COBALT SWEEP',lambda i:(70,150,255) if i<6 else CYAN,11,7)
@anim(40)
def party(im,d,t,T):Paper(26,3).draw(d,t,T);mid(d,'ZANY PARTY',lambda i:RAIN[(i+t//5)%8],15,7.5,0,lambda i:round(math.sin(t*2*math.pi*2/T+i*.9)))
@anim(40)
def sing(im,d,t,T):
    put(im,MIC,4,4-(t//5%2));put(im,MIC,87,4-((t//5+1)%2));mid(d,'ZANY SING',lambda i:PINK if i<4 else CYAN,15,7.5)
    if t in(3,4,9):d.rectangle((12,0,46,15),fill=(0,0,0))
@anim(48)
def jukebox(im,d,t,T):
    for s in(0,1):
        cx=7 if s==0 else 88;d.ellipse((cx-6,2,cx+6,14),fill=(44,44,60));d.ellipse((cx-2,6,cx+2,10),fill=RED if s==0 else CYAN);a=t*2*math.pi*3/T+s;[d.point((cx+math.cos(a+q)*4.4,8+math.sin(a+q)*4.4),(170,170,200)) for q in(0,math.pi)]
    mid(d,'JUKEBOX',lambda i:GOLD if (i+t//4)%7 else WHITE,15,7.5)
@anim(24)
def boss(im,d,t,T):
    on=t%8<4;d.rectangle((0,0,W,H),fill=(90,0,0) if on else (0,0,0));mid(d,'BOSS!',WHITE if on else RED,17,7.5,2,lambda i:(t+i)%2)
    for x in(4,84):d.ellipse((x,3,x+8,12),fill=GOLD if on!=(x>50) else (80,50,0))
@anim(48)
def winner(im,d,t,T):Paper(34,8).draw(d,t,T);put(im,CUP,2,3-(t//4%2));put(im,CUP,84,3-((t//4+1)%2));mid(d,'WINNER',lambda i:GOLD if (i*2+t)%16>2 else WHITE,15,7.5,1)
@anim(56)
def gameover(im,d,t,T):k=min(1,t/16);mid(d,'GAME',RED,15,7.5,0,None,-20+45*k);mid(d,'OVER',RED if t<44 or t%4<2 else (90,10,16),15,7.5,0,None,116-45*k)
@anim(40)
def record(im,d,t,T):border(d,t,[GOLD,ORANGE]);mid(d,'NEW RECORD!',lambda i:GOLD if (i*3+t)%40>4 else WHITE,13,7.5)
@anim(36)
def levelup(im,d,t,T):
    for i in range(12):x=(i*29)%W;y=(16-(t*(1+i%2)+i*7)%18);d.line((x,y,x,y+2),fill=(20,110,40))
    mid(d,'LEVEL UP!',lambda i:LIME if (i*3+t)%36>4 else WHITE,15,7.5,0,lambda i:-(1 if (t//2)%9==i else 0))
@anim(66)
def fireworks(im,d,t,T):
    for k,(x,y) in enumerate(((20,7),(70,6),(46,8),(84,9),(10,8),(58,6))):
        q=t-k*9;c=[RAIN[k%8],RAIN[(k+2)%8],WHITE]
        if -5<=q<0:d.point((x,16+(q+5)*(y-16)/5),WHITE)
        burst(d,x,y,q,c,k,34)
@anim(24)
def applause(im,d,t,T):
    for i in range(6):q=(t+i*5)%8;put(im,HAND if i%2 else HAND.transpose(Image.FLIP_LEFT_RIGHT),4+i*15.5,5-(2 if q<3 else 0))
    for i in range(5):(t+i*3)%8<2 and d.point((12+i*16,1),GOLD)
@anim(56)
def birthday(im,d,t,T):
    Paper(18,5).draw(d,t,T);put(im,CAKE,1,7);put(im,CAKE,84,7)
    for x in(1,84):[d.point((x+q,7-(t//3+q)%2),GOLD) for q in(2,5,8)]
    small(d,'HAPPY',34,0,PINK);small(d,'BIRTHDAY!',26,8,lambda i:RAIN[(i+t//4)%8])
@anim(32)
def alarm(im,d,t,T):
    for x in range(W):k=max(0,math.cos((x/W*2-t/T*2)*math.pi))**3;d.line((x,0,x,15),fill=(round(150*k),0,0) if (x//48)%2==0 else (0,0,round(170*k)))
    t%8<5 and mid(d,'ALARM!',WHITE,15,7.5,1)
@anim(32)
def dance(im,d,t,T):
    for i in range(16):h=2+round(11*abs(math.sin(t*2*math.pi/T*(1+i%3)+i*1.3))*(.6+.4*math.cos(i*.8)**2));d.rectangle((i*6,16-h,i*6+4,15),fill=mix(RAIN[i%8],(0,0,0),.25));d.line((i*6,max(0,14-h),i*6+4,max(0,14-h)),fill=WHITE)
# ---- the small font: 5x7 of X11, for two lines; and the large one for running text
def x11(name):f=PcfFontFile.PcfFontFile(io.BytesIO(gzip.open('/usr/share/fonts/X11/misc/'+name).read()));return {i:g for i,g in enumerate(f.glyph) if g}
X5=x11('5x7-ISO8859-1.pcf.gz')
def rows5(ch):
    g=X5.get(ord(ch)) if ord(ch)<256 else None
    if not g:return None
    (dx,dy),(x0,y0,x1,y1),_,im=g;c=Image.new('1',(6,9));c.paste(im.convert('1'),(x0,7+y0));r=[[1 if c.getpixel((x,y)) else 0 for x in range(6)] for y in range(9)];return r
def small(d,t,x,y,col):
    for i,c in enumerate(t):
        for yy,r in enumerate(rows5(c) or []):
            for xx,v in enumerate(r):v and d.point((x+i*6+xx,y+yy),col(i) if callable(col) else col)
def fonts(faces):
    S,B={},{}
    for o in list(range(33,127))+list(range(161,256)):
        r=rows5(chr(o))
        if r and any(map(any,r)):
            xs=[x for x in range(6) if any(l[x] for l in r)];a,b=min(xs),max(xs);S[chr(o)]=[b-a+1]+[sum(l[x]<<(b-x) for x in range(a,b+1)) for l in r]
    f=F[17]
    for o in list(range(33,127))+list(range(161,384)):
        c=chr(o);w=max(1,round(f.getlength(c)))
        if f.getmask(c).getbbox() is None or f.getmask(c).size==f.getmask('\uffff').size and bytes(f.getmask(c))==bytes(f.getmask('\uffff')):continue
        w=adv(c,17);im=Image.new('1',(w,H));d=ImageDraw.Draw(im);d.fontmode='1';bang(d,0,7.5,1,17) if c=='!' else d.text((0,7.5),c,font=f,fill=1,anchor='lm');B[c]=[w]+[sum((1 if im.getpixel((x,y)) else 0)<<(w-1-x) for x in range(w)) for y in range(H)]
    import panel_icons as Q
    I=Q.icons();letters=''.join(Q.PAL);out=dict(small=S,big=B,faces={},sizes=sizes(S),palette={k:'%02x%02x%02x'%v for k,v in Q.PAL.items()},icons=I,systems=Q.SYSTEMS,games=Q.GAMES,kinds=Q.KINDS,short=Q.SHORT,tint=Q.TINT)
    for k in list(Q.SYSTEMS.values())+[k for _,k in Q.GAMES+Q.KINDS]:assert k in I,k
    if faces:
        sh=Image.open(faces).convert('RGBA');n=sh.width//10
        for i,k in enumerate(NAMES):
            m=n//7;c=Image.new('RGBA',(n,n),(0,0,0,255));c.alpha_composite(sh.crop((i*n,0,i*n+n,n)));q=c.crop((m,m,n-m,n-m)).convert('RGB').resize((16,16),Image.BOX);q=ImageEnhance.Color(ImageEnhance.Brightness(q).enhance(1.55)).enhance(1.5);q=q.quantize(20,dither=0).convert('RGB');out['faces'][k]=q.tobytes().hex()
    return out
sys.path.insert(0,ROOT)
from gifs96 import gif
def sizes(S):
    """letters for names, from large to small: {name: {letter: [width, rows...]}}, every row list starts at the top of the capitals; 'tall' tells their height"""
    out={};chars=[chr(o) for o in list(range(33,127))+list(range(161,256))]
    def crop(im):return [[1 if im.getpixel((x,y)) else 0 for x in range(im.width)] for y in range(im.height)]
    def keep(name,G,tall,gap):out[name]=dict(tall=tall,gap=gap,g={c:[len(r[0])]+[sum(v<<(len(l)-1-x) for x,v in enumerate(l)) for l in r] for c,r in G.items()})
    for px in(23,21,19,17,15,13):                               # Lilita One
        f=ImageFont.truetype(FONT,px);a=f.getbbox('H',anchor='ls');tall=-a[1];G={}
        for c in chars:
            if c!='?' and bytes(f.getmask(c,mode='1'))==bytes(f.getmask('\uffff',mode='1')):continue
            w=max(1,round(f.getlength(c)));im=Image.new('1',(w,min(16,tall+3)));d=ImageDraw.Draw(im);d.fontmode='1'
            if c=='!':t=max(2,px//8);w=t+2;im=im.resize((w,im.height));im.paste(0,(0,0,w,im.height));d=ImageDraw.Draw(im);d.rectangle((1,0,t,tall-t-2),fill=1);d.rectangle((1,tall-t,t,tall-1),fill=1)
            else:d.text((0,tall),c,font=f,fill=1,anchor='ls')
            G[c]=crop(im)
        keep('lilita%d'%px,G,tall,0)
    def rows(file,below):                                       # X11: from the top of the H, as many rows below the line as wanted, nothing empty at the sides
        X=x11(file+'.pcf.gz');P={}
        for c in chars:
            g=X.get(ord(c))
            if g:(dx,dy),(x0,y0,x1,y1),_,im=g;k=Image.new('1',(dx,40));k.paste(im.convert('1'),(x0,20+y0));P[c]=crop(k)
        ink=[y for y in range(40) if any(P['H'][y])];a,b=min(ink),max(ink)+1;G={}
        for c,r in P.items():
            xs=[x for x in range(len(r[0])) if any(l[x] for l in r)]
            if xs:
                if any(any(l) for l in r[:a]) and c.upper() in P and ord(c)>191:continue                     # an accent above a capital has no room
                G[c]=[l[min(xs):max(xs)+1] for l in r[a:b+below]]
        return G,b-a
    for name,file in(('bold10','7x14B'),('bold9','6x13B')):G,n=rows(file,2);keep(name,G,n,1)
    G,n=rows('6x10',1);keep('thin7',G,n,1);fat={}
    for c,r in G.items():w=len(r[0]);fat[c]=[[1 if(x<w and l[x]) or(0<x and l[x-1]) else 0 for x in range(w+1)] for l in r]          # every stroke twice as wide
    keep('fat7',fat,n,1);G,n=rows('5x7',1);keep('thin6',G,n,1);G,n=rows('4x6',1);keep('tiny5',G,n,1);return out
def main():
    faces=sys.argv[1] if len(sys.argv)>1 else None;show=sys.argv[2] if len(sys.argv)>2 else None
    json.dump(fonts(faces),open(ROOT+'fonts.json','w'),separators=(',',':'),ensure_ascii=True);index={};keep=set();rows=[]
    for n,(T,f) in A.items():
        I=[]
        for t in range(T):im,d=new();f(im,d,t,T);I.append(im)
        cs=sorted({c for im in I for _,c in im.getcolors(9999)})
        if len(cs)>250:q=Image.new('RGB',(W,H*T));[q.paste(im,(0,H*i)) for i,im in enumerate(I)];q=q.quantize(200,dither=0).convert('RGB');I=[q.crop((0,H*i,W,H*i+H)) for i in range(T)];cs=sorted({c for im in I for _,c in im.getcolors(9999)})
        b=gif([im.tobytes() for im in I]);o=ROOT+'gifs/'+n+'.gif';open(o,'wb').write(b);g=Image.open(o);assert g.n_frames==T
        for k in range(T):g.seek(k);assert g.convert('RGB').tobytes()==I[k].tobytes(),(n,k)      # read back with another program
        index[n]=dict(name='z'+n[:4]+hashlib.sha1(b).hexdigest()[:3],secs=round(T*.07,2),bytes=len(b));keep.add(n+'.gif');rows.append((n,I))
    for f in os.listdir(ROOT+'gifs'):
        if f.endswith('.gif') and f not in keep:os.remove(ROOT+'gifs/'+f)
    json.dump(index,open(ROOT+'gifs/index.json','w'),indent=1,sort_keys=True);print(len(index),'animations,',sum(v['bytes'] for v in index.values()),'bytes')
    if show:
        os.makedirs(show,exist_ok=True);s=Image.new('RGB',(4*(W*4+8),len(rows)*(H*4+8)),(60,60,60))
        for r,(n,I) in enumerate(rows):
            for c,k in enumerate((.2,.45,.7,.92)):s.paste(I[int(len(I)*k)].resize((W*4,H*4),0),(c*(W*4+8),r*(H*4+8)))
        s.save(show+'/sheet.png')
if __name__=='__main__':main()
