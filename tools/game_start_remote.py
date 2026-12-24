"""Runs on the cabinet; sent over SSH by test_game_start.py. Loads games in the installed cores without RetroArch."""
import json,os,sys,tempfile,shutil,time,base64,zlib,re,subprocess,signal
from ctypes import *
from pathlib import Path
C=json.loads(__CONFIG__);JOBS=C['jobs'];FR=C['frames'];LIM=C['seconds'];PAR=C['parallel'];PLAN=C['bios'];DBG=False
L='/opt/retropie/libretrocores/';so={'lr-mame2003':'lr-mame2003/mame2003_libretro.so','lr-mame2003-plus':'lr-mame2003-plus/mame2003_plus_libretro.so','lr-mame2010':'lr-mame2010/mame2010_libretro.so','lr-fbneo':'lr-fbneo/fbneo_libretro.so','lr-fbalpha2012':'lr-fbalpha2012/fbalpha2012_libretro.so','lr-mame2000':'lr-mame2000/mame2000_libretro.so','lr-mame2015':'lr-mame2015/mame2015_libretro.so'}
opts=dict(re.findall(r'^\s*([\w+.-]+)\s*=\s*"([^"\n]*)"',open('/opt/retropie/configs/all/retroarch-core-options.cfg').read(),re.M))
def prepare(root):
    """Temporary folder: BIOS archives assembled from the cabinet's own BIOS folder, plus links to the games."""
    import zipfile
    R=root+'/roms';os.mkdir(R);B='/home/pi/RetroPie/BIOS/';A='/home/pi/RetroPie/roms/'
    for z,m in PLAN.items():
        if os.path.exists(A+'arcade/'+z+'.zip'):os.symlink(A+'arcade/'+z+'.zip',R+'/'+z+'.zip');continue
        with zipfile.ZipFile(R+'/'+z+'.zip','w',zipfile.ZIP_DEFLATED) as o:
            for n,src in m.items():o.writestr(n,zipfile.ZipFile(B+src.split('!')[0]).read(src.split('!')[1]) if '!' in src else open(B+src,'rb').read())
    J=[]
    for c,k,_ in JOBS:
        d,n=k.split('/',1);J.append((c,R+'/'+n))
        for f in os.listdir(A+d):   # parent sets are found beside the game, as in the real folder
            if f.endswith('.zip') and not os.path.lexists(R+'/'+f):os.symlink(A+d+'/'+f,R+'/'+f)
    return J
def playing():
    # a finished RetroArch that has not been cleaned up yet does not count
    for p in Path('/proc').iterdir():
        try:
            if p.name.isdigit() and (p/'comm').read_text().strip()=='retroarch' and ') Z ' not in (p/'stat').read_text():return True
        except OSError:pass
    return False
def play(core,rom,T,out):
    rompath=rom if rom.startswith('/') else '/home/pi/RetroPie/roms/'+rom
    signal.alarm(int(LIM)+45)   # never outlive the run, even if the connection drops
    os.dup2(os.open(T+'/log',os.O_CREAT|os.O_WRONLY|os.O_TRUNC),1);os.dup2(1,2)
    import faulthandler;faulthandler.enable()
    lib=CDLL(L+so[core]);st={'fmt':0,'f':None,'n':0,'geo':None,'msg':[],'down':set(),'asked':set(),'hash':set(),'snap':{}};keep={}
    class Var(Structure):_fields_=[('key',c_char_p),('value',c_char_p)]
    class Msg(Structure):_fields_=[('msg',c_char_p),('frames',c_uint)]
    class Info(Structure):_fields_=[('path',c_char_p),('data',c_void_p),('size',c_size_t),('meta',c_char_p)]
    def s(p,t):
        keep[t]=create_string_buffer(t.encode());cast(p,POINTER(c_void_p))[0]=addressof(keep[t]);return True
    libc=CDLL('libc.so.6');buf=create_string_buffer(2000);LT=CFUNCTYPE(None,c_int,c_void_p,c_void_p,c_void_p,c_void_p,c_void_p,c_void_p,c_void_p)
    def lg(level,f,*a):
        # floating-point arguments are passed differently, so lines that contain them are logged unformatted
        if level==0 and not DBG:return
        t=string_at(f)
        if re.search(rb'%[-+0-9. ]*l*[fgeE]',t):os.write(2,t.rstrip()+b'\n');return
        libc.snprintf(buf,c_size_t(1990),c_void_p(f),*[c_void_p(x) for x in a]);os.write(2,buf.value.rstrip()+b'\n')
    keep['lg']=LT(lg)
    def env(cmd,p):
        c=cmd&0xffff
        if DBG:os.write(2,('env %d\n'%c).encode())
        if c==27:cast(p,POINTER(c_void_p))[0]=cast(keep['lg'],c_void_p).value;return True
        if c==9:return s(p,'/home/pi/RetroPie/BIOS')
        if c==31 or c==30:return s(p,T if c==31 else os.path.dirname(rompath))
        if c==10:st['fmt']=cast(p,POINTER(c_int))[0];return True
        if c==6:st['msg'].append((cast(p,POINTER(Msg))[0].msg or b'').decode('utf-8','replace'));return True
        if c==15:
            v=cast(p,POINTER(Var))[0];k=v.key.decode()
            if k in opts:
                keep['v'+k]=create_string_buffer(opts[k].encode());cast(p+sizeof(c_void_p),POINTER(c_void_p))[0]=addressof(keep['v'+k]);return True
            return False
        if c==16:
            i=0;V=cast(p,POINTER(Var))   # each core option with its default, which RetroArch uses when the cabinet has no saved value
            while V[i].key:
                k=V[i].key.decode();d=(V[i].value or b'').decode('utf-8','replace')
                if k not in opts and ';' in d:opts[k]=d.split(';',1)[1].strip().split('|')[0]
                i+=1
            return True
        if c==3:cast(p,POINTER(c_bool))[0]=True;return True
        if c==17:cast(p,POINTER(c_bool))[0]=False;return True
        return c in(8,11,16,18,32,35,37)
    def vid(d,w,h,pitch):
        if d and d!=c_void_p(-1).value:st['f']=(d,w,h,pitch)
        st['new']=bool(d)
    def snap(name):
        if not st['f']:return
        d,w,h,pt=st['f'];b=string_at(d,pt*h);px=4 if st['fmt']==1 else 2
        if pt!=w*px:b=b''.join(b[y*pt:y*pt+w*px] for y in range(h))
        st['snap'][name]=[w,h,st['fmt'],base64.b64encode(zlib.compress(b,1)).decode()]
    E=CFUNCTYPE(c_int,c_uint,c_void_p)(lambda c,p:int(bool(env(c,p))));V=CFUNCTYPE(None,c_void_p,c_uint,c_uint,c_size_t)(vid)
    A=CFUNCTYPE(None,c_int16,c_int16)(lambda l,r:None);B=CFUNCTYPE(c_size_t,c_void_p,c_size_t)(lambda d,n:n);P=CFUNCTYPE(None)(lambda:None)
    def inp(port,dev,idx,i):
        st['asked'].add((port,dev,idx,i))
        if port or (dev&255)!=1:return 0
        return sum(1<<b for b in st['down']) if i==256 else int(i in st['down'])
    I=CFUNCTYPE(c_int,c_uint,c_uint,c_uint,c_uint)(inp)
    lib.retro_set_environment(E);lib.retro_set_video_refresh(V);lib.retro_set_audio_sample(A);lib.retro_set_audio_sample_batch(B);lib.retro_set_input_poll(P);lib.retro_set_input_state(I)
    lib.retro_init();g=Info(rompath.encode(),None,0,None);lib.retro_load_game.restype=c_bool;r={'load':bool(lib.retro_load_game(byref(g)))}
    t=time.time();n=0
    if r['load']:
        for p in range(4):lib.retro_set_controller_port_device(p,1)
        coin=int(FR*.5);start=int(FR*.62)
        while n<FR:
            el=time.time()-t
            if el>LIM:break
            st['down']={2} if any(coin+q<=n<coin+q+8 for q in(0,30)) else {3} if start<=n<start+8 or start+60<=n<start+68 else {0} if n>start+100 and (n//20)%3==0 else set()
            lib.retro_run();n+=1
            if n%30==0 and st['f']:st['hash'].add(zlib.adler32(string_at(st['f'][0],st['f'][3]*st['f'][2])))
            if n==coin-2:snap('attract')
        snap('end')
    r.update(frames=n,secs=round(time.time()-t,1),distinct=len(st['hash']),size=st['f'] and st['f'][1:3],msg=st['msg'][:4],asked=sorted(x for x in st['asked'] if x[0]==0)[:20],snap=st['snap'])
    open(out,'w').write(json.dumps(r));os._exit(0)
root=tempfile.mkdtemp(prefix='zanycade-boot-',dir='/home/pi');os.nice(10)
try:
    q=prepare(root) if PLAN else [(c,k) for c,k,_ in JOBS];run={}
    while q or run:
        if q and len(run)<PAR:
            if playing():
                print(json.dumps({'stopped':'someone is playing'}));q=[]
                continue
            c,m=q.pop(0);T=tempfile.mkdtemp(dir=root);sys.stdout.flush();pid=os.fork()
            if pid==0:
                try:play(c,m,T,T+'/out')
                except BaseException as e:open(T+'/out','w').write(json.dumps({'harness':repr(e)}));os._exit(3)
            run[pid]=(c,m,T,time.time());continue
        for pid,(c,m,T,t0) in list(run.items()):
            p,s=os.waitpid(pid,os.WNOHANG)
            if not p:
                if time.time()-t0>LIM+40:os.kill(pid,signal.SIGKILL)
                continue
            del run[pid];r={'core':c,'rom':m,'exit':s,'total':round(time.time()-t0,1)}
            if os.path.exists(T+'/out'):r.update(json.loads(open(T+'/out').read()))
            lg=open(T+'/log','rb').read().decode('utf-8','replace').splitlines() if os.path.exists(T+'/log') else []
            r['bad']=[l[:160] for l in lg if any(w in l.lower() for w in('not found','missing','error','cannot','failed','incorrect','wrong'))][:14];r['tail']=[l[:160] for l in lg[-25:]]
            print(json.dumps(r));sys.stdout.flush();shutil.rmtree(T,ignore_errors=True)
        time.sleep(.2)
finally:
    if os.getpid():shutil.rmtree(root,ignore_errors=True)
