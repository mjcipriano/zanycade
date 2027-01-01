#!/usr/bin/env python3
"""The LED panel's keeper. It alone talks to the panel (pixeljoy.py); everybody else drops it a note and never waits:
  one UDP packet to 127.0.0.1:8421, either JSON or words with tabs between them. See README.md for the notes.
What is shown is decided in layers: say (a person) > flash (boss! winner!) > scene (our games) > game (title) > pick (browsing in the menu) > idle show.
The panel may be switched off and on at any time. Whoever sends a note does not notice, and the panel gets the right picture when it is back."""
import hashlib,json,os,re,signal,socket,struct,subprocess,sys,threading,time,unicodedata
from pixeljoy import Panel,PanelError,frame
HERE=os.path.dirname(os.path.abspath(__file__));W,H=96,16;PORT=int(os.environ.get('PANEL_PORT','8421'));ADDRESS=os.environ.get('PANEL_ADDRESS',os.path.expanduser('~/.local/share/zanycade/panel/address'))   # one line, the Bluetooth address of the panel: panel find
KEEP=os.environ.get('PANEL_KEEP',os.path.expanduser('~/.local/share/zanycade/panel/state.json'));NOW='/dev/shm/zanypanel-%d.json'%PORT
TRY,PAUSE=2.0,(4,4,8,10)                                        # seconds of looking for a panel that is off, and of leaving the radio to the Wi-Fi
COL=dict(red=(255,48,64),orange=(255,128,24),gold=(255,208,32),green=(64,224,80),cyan=(32,200,255),blue=(64,112,255),violet=(176,80,255),pink=(255,72,176),white=(255,255,255),grey=(120,120,150),dark=(44,44,64),black=(0,0,0))
RAIN=['red','orange','gold','green','cyan','blue','violet','pink']
FALL=dict(start='PRESS START',gate='ZANY GATE',wardens='WARDENS',heist='POCKET HEIST',cobalt='COBALT SWEEP',party='ZANY PARTY',sing='ZANY SING',jukebox='JUKEBOX',boss='BOSS!',winner='WINNER',gameover='GAME OVER',record='NEW RECORD!',levelup='LEVEL UP!',applause='BRAVO!',birthday='HAPPY BIRTHDAY!',alarm='ALARM!',studio='ZANYBOTS')
OURS={'battle-at-zany-gate':'gate','wardens-of-the-core-love':'wardens','wardens-of-the-core':'wardens','pocket-heist':'heist','cobalt-sweep':'cobalt','zany-party':'party','zany-sing':'sing','zany-jukebox':'jukebox'}
BROWSE=45                                                       # so long after the last move the idle show comes back
LISTS=['/home/pi/RetroPie/roms/','/home/pi/.emulationstation/gamelists/','/opt/retropie/configs/all/emulationstation/gamelists/']
def log(*a):print(*a,flush=True)
def address():
    try:return open(ADDRESS).read().strip()
    except OSError:raise PanelError('its address is not known yet: panel find')
def colour(c,d='white'):
    if isinstance(c,str):
        if c in COL:return COL[c]
        if re.match(r'^#[0-9a-fA-F]{6}$',c):return tuple(int(c[i:i+2],16) for i in(1,3,5))
    return COL[d]
class Art:
    def __init__(s):
        f=json.load(open(HERE+'/fonts.json',encoding='utf-8'));s.small,s.big=f['small'],f['big'];s.sizes=f['sizes'];s.pal={k:bytes.fromhex(v) for k,v in f['palette'].items()};s.icons=f['icons'];s.systems=f['systems'];s.short=f['short'];s.tints=f['tint'];s.library();s.games=[(re.compile(a),b) for a,b in f['games']];s.kinds=[(re.compile(a),b) for a,b in f['kinds']];s.faces={k:bytes.fromhex(v) for k,v in f['faces'].items()};s.gifs=json.load(open(HERE+'/gifs/index.json'))
    def library(s):
        try:l=json.load(open(HERE+'/library.json'))
        except(OSError,ValueError):l=dict(art=[],names={})
        s.drawn,s.named=l['art'],l['names']
    def rows(s,k):                                              # a symbol by its name, or '@12': number 12 of the library
        return s.drawn[int(k[1:])][0].split('/') if k[:1]=='@' else s.icons.get(k)
    def width(s,t,big):return sum((s.big[c][0] if big else s.small[c][0]+1) if c in(s.big if big else s.small) else (5 if big else 3) for c in t)-(0 if big else 1 if t else 0)
    def put(s,fb,x,y,t,col,big=False):
        F=s.big if big else s.small
        for i,c in enumerate(t):
            g=F.get(c);q=bytes(col[i%len(col)] if isinstance(col,list) else col)
            if g:
                for yy,r in enumerate(g[1:]):
                    if 0<=y+yy<H and r:
                        for xx in range(g[0]):
                            if r>>(g[0]-1-xx)&1 and 0<=x+xx<W:k=((y+yy)*W+x+xx)*3;fb[k:k+3]=q
            x+=(g[0]+(0 if big else 1)) if g else (5 if big else 3)
    def wide(s,t,n):
        F=s.sizes[n];return sum((F['g'][c][0]+F['gap']) if c in F['g'] else max(2,F['tall']//3) for c in t)-F['gap'] if t else 0
    def icon(s,fb,x,k,turned=False):
        I=s.rows(k);y=(H-len(I))//2
        for j,r in enumerate(I):
            for i,c in enumerate(r[::-1] if turned else r):
                if c!='.' and 0<=x+i<W:q=((y+j)*W+x+i)*3;fb[q:q+3]=s.pal[c]
    def line(s,fb,y,t,n,col,a=0,b=W):                                   # in the middle; y: where the capitals begin
        F=s.sizes[n];x=a+(b-a-s.wide(t,n)+1)//2;q=bytes(col)
        for c in t:
            g=F['g'].get(c)
            if g:
                for i,r in enumerate(g[1:]):
                    if r and 0<=y+i<H:
                        for b in range(g[0]):
                            if r>>(g[0]-1-b)&1 and 0<=x+b<W:k=((y+i)*W+x+b)*3;fb[k:k+3]=q
                x+=g[0]+F['gap']
            else:x+=max(2,F['tall']//3)
    def box(s,fb,x1,y1,x2,y2,col):
        x1,x2=max(0,x1),min(W-1,x2)
        for y in range(max(0,y1),min(H-1,y2)+1):
            if x2>=x1:fb[(y*W+x1)*3:(y*W+x2+1)*3]=bytes(col)*(x2-x1+1)
    def fit(s,t,w,big=False):
        while t and s.width(t,big)>w:t=t[:-1]
        return t
    def face(s,fb,n,x):
        f=s.faces.get(n)
        if f:
            for y in range(16):fb[(y*W+x)*3:(y*W+x+16)*3]=f[y*48:y*48+48]
        return 18 if f else 0
def clean(t):
    t=re.sub('[\u0100-\u024f]',lambda m:unicodedata.normalize('NFD',m.group())[0],str(t))         # letters the small type does not have
    return re.sub(r'\s+',' ',str(t).replace('\u2019',"'").replace('\u2013','-')).strip()[:90]
GREAT,UPPER,HALF=('lilita23','lilita21','lilita19','lilita17'),('lilita13','bold10','bold9'),('fat7','thin7','thin6','tiny5')
def words(art,t,info,room):
    """how a name is set best in so many lamps: ('one', size, name), ('info', size, name, line below) or ('two', size, upper, lower)"""
    tall=lambda n:art.sizes[n]['tall'];fits=lambda s,L:next((n for n in L if s and art.wide(s,n)<=room),None)
    n=fits(t,GREAT) or fits(t,('lilita15',) if info else ('lilita15',)+UPPER)
    if n:return ('one',n,t)
    n=fits(t,UPPER)
    if n:
        while info and art.wide(info,'tiny5')>room:info=info.rpartition(' ')[0] or info[:-1]
        return ('info',n,t,info)
    w=t.split(' ');ends=lambda a,b:(re.sub(r'\s*[-:,~/]+$','',a),re.sub(r'^[-:,~/]+\s*','',b))     # a dash or colon at the break says nothing
    cuts=[(ends(' '.join(w[:i]),' '.join(w[i:])),bool(re.search(r'[:~-]$',w[i-1]) or re.match(r'[~-]$',w[i]))) for i in range(1,len(w))] or [((t,''),False)]
    if len(w)==1:                                               # one long word: small letters, and the line below it is free
        n=next((n for n in HALF if art.wide(t,n)<=room),None)
        if n:
            while info and art.wide(info,'tiny5')>room:info=info.rpartition(' ')[0] or info[:-1]
            return ('info',n,t,info)
    for sizes,only in((HALF[:2],True),(HALF,False)):            # between title and subtitle if the letters stay large, else where both halves are about equally long
        for n in sizes:
            size=lambda q:max(art.wide(q[0][0],n),art.wide(q[0][1],n));good=[q for q in cuts if size(q)<=room and(q[1] or not only)]
            if good:return ('two',n)+min(good,key=lambda q:(not q[1],size(q)))[0]
    a=b=''
    while w and art.wide((a+' '+w[0]).strip(),n)<=room:a=(a+' '+w.pop(0)).strip()
    while w and art.wide((b+' '+w[0]).strip(),n)<=room:b=(b+' '+w.pop(0)).strip()
    a,b=ends(a or t[:room//4],b);return ('cut',n,a,ends(b,'')[0])
def rank(w):return {'one':0,'info':5,'two':10,'cut':20}[w[0]]+(GREAT+('lilita15',)+UPPER+HALF).index(w[1])%8
def name(art,t,info,c,ci,icon='',own=False):
    """one picture that stands still: the name as large as it fits, a symbol beside it where there is room. For one of its own (a system, a well-known game) the name may become a little smaller, for the symbol of a kind it may not"""
    fb=bytearray(W*H*3);t=re.sub(r'\s+([:,!?])',r'\1',t);plain=words(art,t,info,W);best,many=plain,0
    pic=art.rows(icon) if icon else None
    if pic:
        iw=len(pic[0])
        for m in(1,2):
            w=words(art,t,info,W-m*(iw+2))
            if m==2 or not own:good=w[1:]==best[1:]              # the second one, or the symbol of a kind: only if the name does not get smaller
            else:
                if w[0]=='cut':      # far too long: the title without its subtitle
                    u=re.split(r':| - |~',t)[0].strip();v=words(art,u,info,W-iw-2) if u!=t and len(u)>3 else w
                    if v[0]!='cut':w=v
                good=True
            if good:best,many=w,m
            else:break
    n=best[1];tall=art.sizes[n]['tall'];width=max(art.wide(x,n) for x in best[2:4] if best[0]!='info' or x is best[2])
    if best[0]=='info':width=max(width,art.wide(best[3],'tiny5'))
    a,b=0,W
    if many:
        gap=min(6,max(2,(W-many*iw-width)//(many+1)));x=(W-many*iw-many*gap-width)//2;x=max(0,x);art.icon(fb,x,icon);a=x+iw+gap;b=a+width
        if many==2:art.icon(fb,min(W-iw,b+gap),icon,own!='system')
    if best[0]=='one':art.line(fb,(H-tall)//2,best[2],n,c,a,b)
    elif best[0]=='info':art.line(fb,(10-tall)//2 if best[3] else (H-tall)//2,best[2],n,c,a,b);best[3] and art.line(fb,11,best[3],'tiny5',ci,a,b)
    else:art.line(fb,(7-tall)//2+(tall<7),best[2],n,c,a,b);art.line(fb,9+(7-tall)//2,best[3],n,c,a,b)
    return bytes(fb)
def paint(art,v):
    """a picture from a note: bytes, or None when it has to run through (too long)"""
    fb=bytearray(W*H*3);t=v.get('t')
    if t=='name':return name(art,clean(v.get('s','')),clean(v.get('i','')),colour(v.get('c')),colour(v.get('ci')),v.get('k',''),v.get('own',False))
    if t=='text':
        s=clean(v.get('s',''));x=art.face(fb,v.get('face'),0);w=art.width(s,True);col=[colour(c) for c in RAIN] if v.get('c')=='rainbow' else colour(v.get('c'))
        if w<=W-x:art.put(fb,x+(W-x-w)//2,0,s,col,True);return bytes(fb)
        if v.get('run'):return None
        L=s.split(' ');best=None                                # two short lines are read faster than one that runs
        for i in range(1,len(L)):
            a,b=' '.join(L[:i]),' '.join(L[i:]);m=max(art.width(a,False),art.width(b,False))
            if m<=W-x and(best is None or m<best[0]):best=(m,a,b)
        if not best:return None
        v=dict(v,t='lines',a=best[1],b=best[2],ca=v.get('c'),cb=v.get('c'));t='lines'
    if t=='lines':
        x=art.face(fb,v.get('face'),0);n=W-x
        for k,y in(('a',-1),('b',7)):
            s=art.fit(clean(v.get(k,'')),n);c=v.get('c'+k);art.put(fb,x+(n-art.width(s,False))//2 if not x else x,y,s,[colour(q) for q in RAIN] if c=='rainbow' else colour(c,'white' if k=='a' else 'gold'))
        return bytes(fb)
    if t=='score':                                              # p: [[name, value, colour], ...]; the first line may be told apart with "lead"
        P=(v.get('p') or [])[:6];n=max(1,len(P));w=W/n
        for i,p in enumerate(P):
            x=int(i*w);c=colour(p[2] if len(p)>2 else 'white')
            for y,s,q in((-1,clean(p[0]),c),(7,clean(p[1]),COL['white'])):
                s=art.fit(s,int(w)-1 if n>1 else W);art.put(fb,x+(int(w)-art.width(s,False))//2,y,s,q)
        return bytes(fb)
    if t=='bar':                                                # s over a bar, v from 0 to 1
        a,b=clean(v.get('s','')),clean(v.get('r',''));c=colour(v.get('c'),'red');art.put(fb,1,-1,art.fit(a,W-4-art.width(b,False)),colour(v.get('cs')));art.put(fb,W-art.width(b,False)-1,-1,b,COL['gold'])
        art.box(fb,0,9,W-1,14,COL['dark']);k=max(0.,min(1.,float(v.get('v') or 0)));n=round(k*(W-2))
        if n or k>0:art.box(fb,1,10,max(1,n),13,c)
        return bytes(fb)
    if t=='versus':
        a,b=clean(v.get('va',0)),clean(v.get('vb',0));ca,cb=colour(v.get('ca'),'red'),colour(v.get('cb'),'blue');art.box(fb,0,0,2,15,ca);art.box(fb,W-3,0,W-1,15,cb)
        for s,x in((a,24),(b,72)):art.put(fb,x-art.width(s,True)//2,0,s,ca if x==24 else cb,True)
        m=clean(v.get('s','VS'));art.put(fb,48-art.width(m,False)//2,3,m,COL['white']);return bytes(fb)
    if t=='clock':
        m=time.localtime(v.get('at') or time.time());h=m.tm_hour%12 or 12;art.put(fb,2,0,'%d:%02d'%(h,m.tm_min),COL['cyan'],True);art.put(fb,58,-1,time.strftime('%a %p',m).upper(),COL['grey']);art.put(fb,58,7,time.strftime('%b ',m).upper()+str(m.tm_mday),COL['gold']);return bytes(fb)
    if t=='pic':
        b=bytes.fromhex(v['hex']);assert len(b)==W*H*3;return b
    raise ValueError('unknown view %r'%t)
def rects(a,b,most):
    """the difference between two pictures as filled boxes, or None when there are too many of them"""
    R=[];open_={}
    for y in range(H):
        A,B=a[y*W*3:y*W*3+W*3],b[y*W*3:y*W*3+W*3];new={}
        if A!=B:
            x=0
            while x<W:
                if A[x*3:x*3+3]==B[x*3:x*3+3]:x+=1;continue
                c=B[x*3:x*3+3];e=last=x
                while e+1<W and B[e*3+3:e*3+6]==c:              # may run over places that are right already
                    e+=1
                    if A[e*3:e*3+3]!=c:last=e
                k=(x,last,c);r=open_.get(k)
                if r:r[3]=y
                else:
                    r=[x,y,last,y,c];R.append(r)
                    if len(R)>most:return None
                new[k]=r;x=last+1
        open_=new
    return R
class Desk:
    """What should be on the panel. Knows nothing about Bluetooth."""
    def __init__(s,art):
        s.art,s.cv=art,threading.Condition();s.say=s.flash=s.scene=s.game=s.pick=None;s.kind={};s.next_video=0;s.watched=False;s.app,s.seen,s.saver,s.n,s.free=None,0,False,0,0;s.best={};s.t0=time.time();s.next_look=0
        try:s.best=json.load(open(KEEP)).get('best',{})
        except(OSError,ValueError):pass
        try:
            g=json.load(open(NOW));s.game=g if s.launcher() else None
        except(OSError,ValueError):pass
    @staticmethod
    def launcher():                                             # is RetroPie's launcher still there?
        for p in os.listdir('/proc'):
            if p.isdigit():
                try:
                    if b'runcommand.sh' in open('/proc/%s/cmdline'%p,'rb').read():return True
                except OSError:pass
        return False
    @staticmethod
    def video():                                                # does the menu's screensaver play a video? Asked from outside: a script at this event freezes the menu (README.md)
        for p in os.listdir('/proc'):
            if p.isdigit():
                try:
                    if open('/proc/%s/comm'%p).read().startswith('omxplayer'):return True
                except OSError:pass
        return False
    def note(s,raw):
        try:
            t=raw.decode('utf-8','replace').strip()
            if t.startswith('{'):m=json.loads(t)
            else:
                w=t.split('\t');m={'k':w[0]}
                if w[0]=='start':m.update(system=(w[1:2] or [''])[0],rom=(w[3:4] or [''])[0])
                elif w[0]=='say':m.update(v={'t':'text','s':' '.join(w[1:]),'c':'rainbow','run':1})
                elif w[0]=='pick':m.update(w=w[1:])
                elif w[0]=='saver':m.update(on=w[1:2]!=['0'])
            with s.cv:
                if s.take(m):s.cv.notify_all()
        except Exception as e:log('a note I do not understand:',repr(e)[:120],raw[:80])
    def views(s,v):
        L=v if isinstance(v,list) else [v]
        if not L or len(L)>12:raise ValueError('views')
        for x in L:
            if x.get('t')=='anim':
                if x.get('n') not in s.art.gifs:raise ValueError('no such animation')
            elif x.get('t')!='gif':paint(s.art,x)               # a wrong note shall fail here and not in the thread of the panel
        return L
    def layer(s,v,secs=None):s.n+=1;L=s.views(v);return dict(v=L,n=s.n,t=time.time(),end=time.time()+secs if secs else None)
    def take(s,m):
        k=m.get('k');t=time.time()
        if k=='scene':
            s.seen=t;s.app=clean(m.get('app','?'))
            if s.scene and s.scene['v']==(m['v'] if isinstance(m['v'],list) else [m['v']]):return False
            s.scene=s.layer(m['v'])
        elif k=='flash':s.seen=t;s.flash=s.layer(m['v'],max(.5,min(20,float(m.get('secs') or 3))))
        elif k=='calm':s.flash=None
        elif k=='bye':s.scene=s.flash=None;s.app=None
        elif k=='say':s.say=s.layer(m['v'],max(1,min(3600,float(m.get('secs') or 15))))
        elif k=='hush':s.say=None
        elif k=='start':
            s.scene=s.flash=s.pick=None;s.saver=False;s.game=s.layer(s.title(clean(m.get('system','')),str(m.get('rom','')))) ;s.memo(s.game)
        elif k=='end':s.game=s.scene=s.flash=None;s.memo(None);s.t0=t
        elif k=='saver':
            if bool(m.get('on'))==s.saver:return False
            s.saver=bool(m.get('on'));s.t0=t;s.pick=None
        elif k=='pick':
            s.n+=1;s.pick=dict(v=s.browse([clean(x) for x in m['w']]),n=s.n,t=t,end=t+BROWSE)      # not painted here: of twenty names that race by only some are ever shown
            s.saver=False;s.t0=t+BROWSE
        elif k=='best':                                         # {"k":"best","app":"zany-party","rows":[["AAA","1200"],...]} for the idle show
            a,r=str(m['app']),[[clean(x[0])[:12],clean(x[1])[:12]] for x in m['rows'][:3]]
            if a not in OURS:raise ValueError('who?')
            if s.best.get(a)!=r:
                s.best[a]=r;os.makedirs(os.path.dirname(KEEP),exist_ok=True);json.dump({'best':s.best},open(KEEP+'.new','w'));os.replace(KEEP+'.new',KEEP)
            return False
        elif k=='free':s.free=t+60*max(0,min(600,float(m.get('min',10))))
        else:raise ValueError('which note?')
        return True
    def memo(s,g):
        try:
            if g:json.dump(g,open(NOW,'w'))
            else:os.remove(NOW)
        except OSError:pass
    def title(s,system,rom):
        stem=os.path.splitext(os.path.basename(rom))[0]
        if system=='love2d' and stem in OURS:return [{'t':'anim','n':OURS[stem]}]
        name,year,by=stem,'',''
        for d in LISTS:
            try:x=open(d+re.sub(r'[^\w.+-]','',system)+'/gamelist.xml',encoding='utf-8',errors='replace').read()
            except OSError:continue
            from xml.sax.saxutils import escape,unescape
            k=escape(os.path.basename(rom))+'</path>';i=max(x.find('/'+k),x.find('<path>'+k))      # not hsf2.zip for sf2.zip
            if i<0:continue
            g=x[x.rfind('<game',0,i):x.find('</game>',i)]
            def f(n):q=re.search('<%s>(.*?)</%s>'%(n,n),g,re.S);return unescape(q.group(1),{'&quot;':'"','&apos;':"'"}).strip() if q else ''
            name,year,by=f('name') or name,f('releasedate')[:4],f('developer') or f('publisher');break
        if system in('godot-engine','godot','MakeCode','love','love2d'):return s.ours(name,system)
        return s.card(name,year,by,system)
    @staticmethod
    def bare(name):                                             # without what stands in brackets, also brackets in brackets and broken ones
        n=re.sub(r'\s*\((?:[^()]|\([^()]*\))*\)|\s*\[[^\]]*\]','',name.split(' / ')[0]);return re.sub(r'\s*[(\[].*$|[)\]]+\s*$','',n).strip() or name
    @staticmethod
    def tint(name):return RAIN[int(hashlib.md5(name.encode()).hexdigest(),16)%8]
    def card(s,name,year='',by='',system='',kind='game'):
        n=s.bare(name).upper();return [{'t':'name','s':n or '?','i':((year if year.strip('0') else '')+' '+by.upper()).strip(),'c':s.tint(n),'ci':'white',**s.symbol(system,n,kind)}]
    def symbol(s,system,n,kind):
        if kind=='system':k=s.art.systems.get(system);return dict(k=k,own='system',c=s.art.tints.get(k) or s.tint(n)) if k else {}
        if kind!='game':return {}
        i=s.art.named.get(n)
        if i is not None:return dict(k='@%d'%i,own=True,c=s.art.drawn[i][1])
        k=next((k for r,k in s.art.games if r.search(n)),None)
        if k:return dict(k=k,own=True,c=s.art.tints.get(k) or s.tint(n))
        k=s.kind.get(n);return dict(k=k) if k else {}
    def learn(s):
        """what kind of game each one is, from the game lists; the menu does not tell. Runs beside everything else"""
        import glob
        from xml.sax.saxutils import unescape
        K={}
        for d in LISTS:
            for f in glob.glob(d+'*/gamelist.xml'):
                try:x=open(f,encoding='utf-8',errors='replace').read()
                except OSError:continue
                for g in x.split('</game>'):
                    a,b=g.find('<name>'),g.find('<genre>')
                    if a<0 or b<0:continue
                    v=unescape(g[b+7:g.find('</genre>',b)],{'&apos;':"'"});k=next((k for r,k in s.art.kinds if r.search(v)),None)
                    if k:K[clean(s.bare(unescape(g[a+6:g.find('</name>',a)],{'&quot;':'"','&apos;':"'"}))).upper()]=k
                time.sleep(.05)
        s.kind=K;log('the kinds of',len(K),'games')
    def browse(s,w):
        kind,w=w[0],w[1:]+['']*6
        if kind=='system':return s.card(s.art.short.get(w[0]) or w[1] or w[0],system=w[0],kind='system')
        if kind not in('game','folder'):raise ValueError('pick what?')
        if w[0] in('godot-engine','godot','MakeCode','love','love2d'):return s.ours(w[1],w[0],kind)
        return s.card(w[1],w[2],w[3],w[0],kind)
    def ours(s,name,system,kind='game'):                        # our own games are called after their files: ZanyBattle-v0.19
        m=re.match(r'^(.*?)[-_ ]?v(\d[\d.]*)$',name);n,v=(m.group(1),' '+m.group(2)) if m else (name,'')
        n=re.sub(r'(?<=[a-z])(?=[A-Z])|[-_]+',' ',re.sub('^arcade-','',n)).strip();return s.card((n or name)+v,system=system,kind=kind)
    def idle(s):
        L=[{'t':'anim','n':'logo','secs':21.8},{'t':'anim','n':'start','secs':4.5},{'t':'clock','secs':6}]
        if s.saver:
            B=[]
            for a,r in sorted(s.best.items()):
                if r:B.append([{'t':'anim','n':OURS[a],'secs':5.6},{'t':'lines','a':'BEST: '+r[0][0],'b':r[0][1],'ca':'white','cb':'gold','secs':4}]+([{'t':'score','p':[[x[0],x[1],c] for x,c in zip(r[1:],('cyan','orange'))],'secs':4}] if len(r)>1 else []))
            L[2:2]=[{'t':'text','s':'1 TO 6 PLAYERS','c':'cyan','secs':5},{'t':'anim','n':'fireworks','secs':4.6}]
            for i,b in enumerate(B):L+=b+([{'t':'anim','n':('dance','logo')[i//2%2],'secs':7.2}] if i%2 else [])
        return L
    def want(s):
        """(key, view, seconds until something else may be due)"""
        t=time.time()
        for n in('say','flash','pick'):
            l=getattr(s,n)
            if l and l['end']<=t:setattr(s,n,None)
        if s.scene and t-s.seen>20:s.scene=s.app=None;log('a game fell silent')
        if s.game and t>s.next_look:
            s.next_look=t+10
            if t-s.game['t']>12 and not s.launcher():s.game=None;s.memo(None)
        if not(s.scene or s.game) and t>s.next_video:
            s.next_video=t+4;v=s.video()
            if v!=s.saver and(v or s.watched):s.take(dict(k='saver',on=v))
            s.watched=v
        for n in('say','flash','scene','game','pick'):
            l=getattr(s,n)
            if l:return s.turn(n+str(l['n']),l['v'],l['t'],min(2,l['end']-t if l['end'] else 9))
        return s.turn('idle%d'%s.saver,s.idle(),s.t0,2)
    def turn(s,key,L,t0,due):
        if len(L)==1:i,r=0,9
        else:
            D=[max(1.,float(v.get('secs') or 5)) for v in L];x=max(0,time.time()-t0)%sum(D);i=0
            while x>=D[i]:x-=D[i];i+=1
            r=D[i]-x
        v=L[i]
        if v['t']=='clock':v=dict(v,at=int(time.time()//60*60))
        return key+'.%d'%i+(str(v['at']) if v['t']=='clock' else ''),v,max(.02,min(due,r))
class Link(threading.Thread):
    """The only one that talks to the panel, and the only one that ever waits for it."""
    def __init__(s,desk,make=Panel):
        super().__init__(daemon=True);s.desk,s.art,s.make=desk,desk.art,make;s.p=None;s.fb=None;s.key=None;s.have=set();s.todo=[];s.slots={};s.stop=False;s.stat=dict(draws=0,boxes=0,links=0);s.words='';s.took=0;s.nurse=s.revived=0;s.busy=0
        try:s.slots=json.load(open(KEEP+'.slots'))
        except(OSError,ValueError):pass
    def rest(s,secs):
        with s.desk.cv:s.desk.cv.wait(secs)
    def chip(s,why):
        """does the Bluetooth of this computer still answer? If not, revive.sh switches the chip off and on"""
        t=time.time()
        if t<s.nurse:return
        s.nurse=t+45
        def do(*a,secs):
            try:return subprocess.run(['sudo','-n']+list(a),stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=secs)
            except(OSError,subprocess.SubprocessError) as e:log(e);return None
        r=do('timeout','4','hciconfig','hci0','version',secs=8)
        if r is not None and r.returncode==0 and b'HCI Version' in r.stdout and 'refused' not in why:return
        log('the Bluetooth chip hangs:',why);r=do('sh',HERE+'/revive.sh',secs=150);log(r.stdout.decode().strip() if r else 'no luck');s.nurse=time.time()+180;s.revived+=1
    def run(s):
        miss=0
        while not s.stop:
            if s.desk.free>time.time():time.sleep(1);continue
            why=''
            try:
                s.p=s.make(address());s.p.open(TRY);s.stat['links']+=1;log('panel there, firmware',s.p.version());miss=0;s.fb=s.key=None;s.show()
            except PanelError as e:
                why=str(e)
                if miss==0 or s.fb is not None:log('no panel:',e)
            except Exception as e:why='';log('trouble:',repr(e))
            try:s.p and s.p.close()
            except Exception:pass
            if why and('silent' in why or 'refused' in why or 'No such' in why or 'stuck' in why or miss>=3):s.chip(why)
            s.fb=s.key=None;time.sleep(PAUSE[min(miss,len(PAUSE)-1)]);miss+=1
    def learn(s):
        s.have={n for n,g in s.art.gifs.items() if s.p.has(g['name'])};s.todo=[n for n in sorted(s.art.gifs,key=lambda n:(n!='logo',n!='start',n)) if n not in s.have]
        keep={g['name'] for g in s.art.gifs.values()}
        for n in s.slots.get('gifs',[]):
            if n not in keep:s.p.forget(n)
        s.slots['gifs']=sorted(keep);s.save()
    def save(s):
        try:os.makedirs(os.path.dirname(KEEP),exist_ok=True);json.dump(s.slots,open(KEEP+'.slots.new','w'));os.replace(KEEP+'.slots.new',KEEP+'.slots')
        except OSError as e:log('cannot write:',e)
    def show(s):
        alive=time.time();on=s.p.info.get('on',True);known=False;lost=0         # a panel switched off with its remote keeps the line but hears next to nothing
        while not s.stop and s.desk.free<=time.time():
            with s.desk.cv:
                key,v,due=s.desk.want()
                spare=s.todo and not s.desk.game and not s.desk.scene and not s.desk.say
                if not on or key==s.key and known:s.desk.cv.wait(1 if not on else .02 if spare else min(due,1));key,v,due=s.desk.want()
            t=time.time()
            if t-alive>(4 if on else 1.5):                                       # still there? switched off with its remote?
                alive=t;s.p._write(frame(0x10,b'\x01'));r=s.p._reply(0x10,2)
                if not r:
                    s.p._write(frame(0x10,b'\x01'));r=s.p._reply(0x10,3)
                    if not r:raise PanelError('it has fallen silent')
                if on!=(r[0]==1):on=r[0]==1;s.key=s.fb=None;log('panel switched','on' if on else 'off')
            if not on:continue
            if not known:known=True;s.learn()
            if key!=s.key:
                t=time.time()
                if not s.put(v):
                    s.key=s.fb=None;lost+=1;alive=0             # look at once whether it is switched off
                    if lost>2:raise PanelError('pictures get lost')
                    continue
                lost=0
                s.key=key;s.took=round(time.time()-t,2);s.words=v.get('s') or v.get('n') or(v.get('a','')+' / '+v.get('b','') if v['t']=='lines' else v['t'])
            elif spare and due>.5:
                n=s.todo.pop(0);g=s.art.gifs[n];ok=s.p.keep(g['name'],open(HERE+'/gifs/%s.gif'%n,'rb').read());log('sent',n,ok);ok and s.have.add(n);s.key=s.fb=None;s.p.box=[]
    def put(s,v):
        if v['t']=='anim':
            n=v['n']
            if n in s.have:
                s.fb=None
                if s.p.gif(s.art.gifs[n]['name'],70):return True
                s.have.discard(n);s.todo.append(n)
            v={'t':'text','s':FALL.get(n,'ZANYCADE'),'c':'rainbow'}
        if v['t']=='gif':
            b=open(v['path'],'rb').read();n='zcg'+hashlib.sha1(b).hexdigest()[:5]
            if b[:6]!=b'GIF89a' or struct.unpack('<HH',b[6:10])!=(W,H):log('not a GIF of 96x16:',v['path']);v={'t':'text','s':'NO PICTURE'}
            else:
                s.fb=None
                if not s.p.has(n):
                    U=s.slots.setdefault('user',[])
                    while len(U)>=12:s.p.forget(U.pop(0))
                    if not s.p.keep(n,b):return False
                    U.append(n);s.save()
                return s.p.gif(n,int(v.get('ms') or 70))
        b=paint(s.art,v)
        if b is None:return s.run_text(v)
        if s.fb==b:return True
        R=rects(s.fb,b,8) if s.fb else None
        if R is not None:
            s.stat['boxes']+=len(R)
            for x1,y1,x2,y2,c in R:
                if not s.p.rect(x1,y1,x2,y2,c):return False
            s.fb=b;return True
        s.stat['draws']+=1
        if not s.p.draw(b) and not s.p.draw(b):return False
        s.fb=b;return True
    def run_text(s,v):
        t=clean(v.get('s',''));G=[];C=[];c=v.get('c')
        for i,ch in enumerate(t):
            g=s.art.big.get(ch);G.append((g[0],g[1:]) if g else (5,[0]*16));C.append(colour(RAIN[i%8]) if c=='rainbow' else colour(c))
        k=hashlib.sha1((t+str(c)).encode()).hexdigest()[:10];T=s.slots.setdefault('text',[]);s.fb=None      # [[key, slot], ...]: what runs again is not written again
        slot=next((x[1] for x in T if x[0]==k),None);slot=slot if slot and s.p.has(slot) else None;T[:]=[x for x in T if x[0]!=k or slot];fresh=slot is None
        if fresh:
            slot=next(('zct%d'%i for i in range(9) if all(x[1]!='zct%d'%i for x in T)),None) or T[0][1];T[:]=[x for x in T if x[1]!=slot]
            if not s.p.text_file(slot,G):return False
        T[:]=[x for x in T if x[0]!=k]+[[k,slot]]
        if fresh:s.save()
        if s.p.text_show(slot,C):return True
        T[:]=[x for x in T if x[0]!=k];s.save();return False
def main():
    u=socket.socket(socket.AF_INET,socket.SOCK_DGRAM);u.bind(('127.0.0.1',PORT));art=Art();desk=Desk(art);link=Link(desk);link.start();threading.Thread(target=desk.learn,daemon=True).start();log('listening on',PORT)
    def quit_(*a):
        link.stop=True;raise SystemExit
    signal.signal(signal.SIGTERM,quit_)
    while True:
        b,who=u.recvfrom(65000)
        if b.strip()==b'how':u.sendto(json.dumps(dict(panel=bool(link.p and link.p.fd and link.key),showing=link.key,words=link.words,took=link.took,revived=link.revived,animations=len(link.have),waiting=len(link.todo),app=desk.app,**link.stat)).encode(),who);continue
        desk.note(b)
if __name__=='__main__':main()
