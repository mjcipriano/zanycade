#!/usr/bin/env python3
"""Without a panel: a pretend one that can be switched off at any moment.   python3 panel/test_zanypanel.py [PREVIEW.png]"""
import json,os,socket,subprocess,sys,tempfile,threading,time
D=tempfile.mkdtemp();open(D+'/address','w').write('AA:BB:CC:DD:EE:FF');os.environ.update(PANEL_ADDRESS=D+'/address',PANEL_KEEP=D+'/state.json',PANEL_PORT='8499');sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import zanypanel as Z
from pixeljoy import PanelError
Z.TRY,Z.PAUSE=.05,(.1,);asked=[];Z.Link.chip=lambda s,why:asked.append(why)
class Fake:
    on=True;files={};fb=None;mode=None;log=[];power=True
    def __init__(s,mac):s.fd=None;s.box=[];s.info={'on':Fake.power}
    def up(s):
        if not Fake.on:s.fd=None;raise PanelError('line lost')
    def open(s,secs):s.up();s.fd=1;return s
    def close(s):s.fd=None
    def version(s):return 'fake'
    def has(s,n):s.up();return n in Fake.files
    def forget(s,n):s.up();Fake.files.pop(n,None);return True
    def keep(s,n,b):s.up();time.sleep(.01);Fake.files[n]=b;Fake.mode='upload';return True
    def gif(s,n,ms=0):s.up();k=n in Fake.files;Fake.mode=n if k else Fake.mode;Fake.fb=None;return k
    def text_file(s,n,g):s.up();Fake.files[n]=g;Fake.log.append('file '+n);return True
    def text_show(s,n,c):s.up();assert n in Fake.files;Fake.mode=n;Fake.fb=None;return True
    def draw(s,b):s.up();assert len(b)==4608;Fake.fb=bytearray(b);Fake.mode='draw';return True
    def rect(s,a,b,c,d,q):
        s.up();assert Fake.fb is not None
        for y in range(b,d+1):Fake.fb[(y*96+a)*3:(y*96+c+1)*3]=bytes(q)*(c-a+1)
        return True
    def _write(s,b):s.up()
    def _reply(s,c,secs):s.up();return bytes([1 if Fake.power else 0])
art=Z.Art();desk=Z.Desk(art);link=Z.Link(desk,Fake);link.start();bad=0
def ok(n,x):
    global bad;bad+=not x;print('ok   ' if x else 'WRONG',n)
def say(**m):desk.note(json.dumps(m).encode())
def until(f,secs=4):
    t=time.time()
    while time.time()-t<secs:
        if f():return True
        time.sleep(.01)
    return False
G=lambda n:art.gifs[n]['name']
ok('the logo after starting',until(lambda:Fake.mode==G('logo') and len(link.have)==len(art.gifs)));ok('every animation is on the panel',len([f for f in Fake.files if f.startswith('z') and not f.startswith('zct')])==len(art.gifs))
T={'t':'text','s':'HELLO','c':'gold'};say(k='scene',app='x',v=T);ok('a game shows something',until(lambda:Fake.fb and bytes(Fake.fb)==Z.paint(art,T)))
t=time.time()
for i in range(200):say(k='scene',app='x',v={'t':'bar','s':'BOSS','v':i/200})
ok('200 notes take %.1f ms each, and none waits'%((time.time()-t)*5),time.time()-t<1.5);B={'t':'bar','s':'BOSS','v':199/200};ok('the last one counts',until(lambda:bytes(Fake.fb)==Z.paint(art,B)))
say(k='flash',v={'t':'anim','n':'boss'},secs=.6);ok('boss!',until(lambda:Fake.mode==G('boss')));ok('and back to the bar',until(lambda:Fake.fb and bytes(Fake.fb)==Z.paint(art,B)))
Fake.on=False;Fake.fb=None;Fake.mode=None;t=time.time();say(k='scene',app='x',v=T);say(k='flash',v={'t':'anim','n':'winner'},secs=.5);ok('panel off: a note still takes no time',time.time()-t<.05);time.sleep(.8);ok('nothing reaches it',Fake.mode is None)
Fake.on=True;ok('panel on again: the right picture by itself',until(lambda:Fake.fb and bytes(Fake.fb)==Z.paint(art,T)))
for i in range(25):Fake.on=i%2==0;time.sleep(.03);say(k='scene',app='x',v={'t':'text','s':str(i)})
Fake.on=True;ok('switched 25 times while playing',until(lambda:Fake.fb and bytes(Fake.fb)==Z.paint(art,{'t':'text','s':'24'})) and link.is_alive())
Fake.files.clear();Fake.on=False;time.sleep(.2);Fake.on=True;say(k='flash',v={'t':'anim','n':'boss'},secs=1);ok('an empty panel during a game: words instead of the animation',until(lambda:Fake.fb and bytes(Fake.fb)==Z.paint(art,{'t':'text','s':'BOSS!','c':'rainbow'}),.9))
say(k='bye');ok('afterwards it gets its animations again',until(lambda:not link.todo and Fake.mode==G('logo')))
L={'t':'text','s':'THE LONG NAME OF A GAME THAT RUNS THROUGH','run':1};n=len(Fake.log);say(k='say',v=L,secs=1);ok('long text runs',until(lambda:(Fake.mode or '').startswith('zct')));until(lambda:desk.want()[0].startswith('idle'));say(k='say',v=L,secs=1);until(lambda:(Fake.mode or '').startswith('zct'));ok('and is stored only once',len(Fake.log)==n+1)
desk.note(b'start\tarcade\tlr-mame2003\t/home/pi/RetroPie/roms/arcade/pacman.zip');ok('a game starts',desk.game and desk.game['v'][0]['s']=='PACMAN');desk.note(b'start\tlove2d\tlove\t/x/zany-party.love');ok('one of ours',desk.game['v'][0]['n']=='party');desk.note(b'end');ok('and ends',desk.game is None)
os.mkdir(D+'/arcade');open(D+'/arcade/gamelist.xml','w').write('<gameList><game><path>./hsf2.zip</path><name>Hyper</name></game><game><path>./sf2.zip</path><name>Street &amp; Fighter (World 910522)</name><releasedate>19910206T000000</releasedate><developer>Capcom</developer></game></gameList>');Z.LISTS=[D+'/'];v=desk.title('arcade','/x/sf2.zip');ok('the right title, not one that ends the same',v[0]['s']=='STREET & FIGHTER' and v[0]['i']=='1991 CAPCOM')
for junk in(b'',b'\xff\x00\x01',b'{"k":',b'{"k":"scene"}',b'{"k":"flash","v":{"t":"anim","n":"../x"}}',b'{"k":"scene","v":{"t":"score","p":[[1]]}}',b'{"k":"say","v":[]}',b'[]',b'{"k":"pic","v":{"t":"pic","hex":"00"}}',b'what\tis'):desk.note(junk)
ok('nonsense harms nobody',link.is_alive() and desk.scene is None)
say(k='best',app='zany-party',rows=[['DOT','1200'],['EMI','900'],['BRR','800']]);desk.note(b'saver\t1');ok('the idle show knows the best',any(v.get('a')=='BEST: DOT' for v in desk.idle()) and json.load(open(D+'/state.json'))['best'])
Fake.power=False;ok('notices the remote',until(lambda:link.key is None,6));Fake.fb=None;Fake.mode=None;say(k='scene',app='x',v=T);time.sleep(.3);ok('switched off with the remote: stays dark',Fake.mode is None);Fake.power=True;ok('and comes back',until(lambda:Fake.fb and bytes(Fake.fb)==Z.paint(art,T),7))
say(k='bye');desk.game=None;time.sleep(.3);n=len(Fake.log)
C=lambda *w:desk.browse(list(w))
desk.note(b'pick\tsystem\tarcade\tArcade\t2229');ok('a system in the menu: one screen, no numbers',len(C('system','arcade','Arcade','2229'))==1 and until(lambda:Fake.fb and bytes(Fake.fb)==Z.paint(art,C('system','arcade','Arcade')[0])))
t=time.time()
for i in range(300):desk.note(('pick\tgame\tarcade\tGame %d (World)\t1987\tTaito\t1-4'%i).encode())
ok('racing through 300 games: %.2f ms each'%((time.time()-t)/.3),time.time()-t<1.5);ok('the one where it stops is shown',until(lambda:Fake.fb and bytes(Fake.fb)==Z.paint(art,C('game','arcade','Game 299','1987','Taito')[0])))
def drawn(v):
    L=[];o=art.line;art.line=lambda fb,y,t,n,c,*q:(L.append((y,t,n)),o(fb,y,t,n,c,*q));Z.paint(art,v[0]);art.line=o;return L
ok('a short name has the whole height',[x[2] for x in drawn(C('game','x','1942','1984','Capcom'))]==['lilita23']);d=drawn(C('game','x','Ms. Pac-Man','1982','Midway'));ok('a middle one: year and maker below, on the same screen',[x[1] for x in d]==['MS. PAC-MAN','1982 MIDWAY'])
d=drawn(C('game','x','Street Fighter II : The World Warrior (World 910522)','1991','Capcom'));ok('a long one: two halves, broken at the colon',[x[1] for x in d]==['STREET FIGHTER II','THE WORLD WARRIOR']);d=drawn(C('game','x','Wonder Boy III - Monster Lair','1988','Sega'));ok('or at the dash',[x[1] for x in d]==['WONDER BOY III','MONSTER LAIR'])
d=drawn(C('game','x','Teenage Mutant Hero Turtles and the Extraordinarily Long Adventure in Time'));ok('much too long: whole words, as many as fit',len(d)==2 and 'TEENAGE MUTANT HERO TURTLES AND THE EXTRAORDINARILY LONG ADVENTURE IN TIME'.startswith(d[0][1]+' '+d[1][1]));ok('and nothing is written to the panel',len(Fake.log)==n)
desk.note(b'pick\tgame\tnes\t'+'Pok\u00e9mon \u65e5\u672c'.encode()+b'\t\t\t');ok('letters it does not know do no harm',desk.pick and link.is_alive());desk.note(b'pick');desk.note(b'pick\tgame');desk.note(b'pick\tnonsense\tx')
desk.note(b'start\tarcade\tx\t/x/sf2.zip');ok('a game that starts goes before',desk.want()[0].startswith('game'));desk.note(b'end');desk.note(b'pick\tfolder\tnes\tHomebrew');desk.pick['end']=0;ok('after a while the idle show',desk.want()[0].startswith('idle'));desk.note(b'pick\tgame\tnes\tX');desk.note(b'saver\t1');ok('and the screensaver has its own',desk.want()[0].startswith('idleTrue'.replace('True','1')))
Fake.on=False;ok('a panel that stays away: it looks whether the chip still answers',until(lambda:len(asked)>0,3));Fake.on=True;until(lambda:link.key,3)
say(k='bye');desk.game=desk.pick=None;desk.saver=False;Z.Desk.video=staticmethod(lambda:True);desk.next_video=0;ok('a video of the screensaver is noticed from outside',desk.want()[0].startswith('idle1'));Z.Desk.video=staticmethod(lambda:False);desk.next_video=0;ok('and its end',desk.want()[0].startswith('idle0'))
import random;r=random.Random(3)
for i in range(300):
    a=bytearray(Z.paint(art,{'t':'score','p':[['P%d'%j,r.randint(0,999),r.choice(Z.RAIN)] for j in range(r.randint(1,6))]}));b=Z.paint(art,{'t':'bar','s':'X','v':r.random()}) if i%2 else Z.paint(art,{'t':'text','s':str(r.randint(0,9999))})
    for x1,y1,x2,y2,c in Z.rects(a,b,9999):art.box(a,x1,y1,x2,y2,c)
    if bytes(a)!=b:ok('boxes make the same picture',False);break
else:ok('boxes make the same picture (300 pairs)',True)
if len(sys.argv)>1:
    V=[T,{'t':'text','s':'PLAYER 1 JOINS!','c':'red','face':'dot'},{'t':'lines','a':'NOW SINGING','b':'EMILY','face':'emily'},{'t':'score','p':[['P1',12,'red'],['P2',9,'blue'],['P3',22,'gold'],['P4',3,'green'],['P5',17,'violet'],['P6',8,'orange']]},{'t':'score','p':[['DOT',1250,'red'],['EMI',980,'blue']]},{'t':'bar','s':'GRUMBLE','r':'W12','v':.63},{'t':'versus','va':3,'vb':2},{'t':'clock'},{'t':'lines','a':'WAVE 12','b':'GATE 80%'},{'t':'lines','a':'BEST: DOT','b':'1,200 POINTS'},{'t':'text','s':'1 TO 6 PLAYERS','c':'cyan'},{'t':'text','s':'PAC-MAN','c':'gold'}]
    from PIL import Image
    s=Image.new('RGB',(2*584,(len(V)+1)//2*104),(60,60,60))
    for i,v in enumerate(V):s.paste(Image.frombytes('RGB',(96,16),Z.paint(art,v)).resize((576,96),0),(i%2*584,i//2*104))
    s.save(sys.argv[1])
print('%d wrong'%bad);sys.stdout.flush();os._exit(bad>0)
