#!/usr/bin/env python3
"""Talks to a PixelJoy LED panel (P0AD, 96x16) over Bluetooth LE with nothing but Python and Linux (3.7 or newer, no packages).
The protocol was worked out by others, see github.com/rgr4y/pixeljoy-ble, sdylewski/openJoy and rarous/now-playing (MIT).
Only what is known to be harmless is sent: no firmware, no partitions, no clock style above 9 (a wrong one writes into the panel's memory).
  p = Panel('AA:BB:CC:DD:EE:FF'); p.open(); p.draw(rgb) (96*16*3 bytes, painted at once, nothing is stored); p.brightness(40); p.close()"""
import ctypes,os,select,socket,struct,time
class PanelError(Exception):pass
class _addr(ctypes.Structure):_fields_=[('family',ctypes.c_ushort),('psm',ctypes.c_ushort),('bd',ctypes.c_ubyte*6),('cid',ctypes.c_ushort),('kind',ctypes.c_ubyte)]
_libc=ctypes.CDLL(None,use_errno=True)
def crc(data):
    c=0xFFFF
    for b in data:
        c^=b
        for _ in range(8):c=c>>1^0xA001 if c&1 else c>>1
    return struct.pack('<H',c)
_T=[0]*256
for _i in range(256):
    _c=_i
    for _ in range(8):_c=_c>>1^0xA001 if _c&1 else _c>>1
    _T[_i]=_c
def crc(data):                                                  # the same with a table: the cabinet sends some thousand bytes a picture
    c=0xFFFF
    for b in data:c=c>>8^_T[(c^b)&255]
    return struct.pack('<H',c)
def frame(cmd,payload=b''):
    if len(payload)>247:raise PanelError('too long for one frame')
    f=bytes([0xA0,cmd,3+len(payload)])+payload;return f+crc(f)
class Panel:
    W,H=96,16
    def __init__(s,mac,log=None):s.mac,s.log,s.fd,s.mtu,s.box,s.session=mac,log,None,23,[],os.getpid()%500;s.info={}
    # ---- the line: ATT over an L2CAP socket
    def open(s,secs=12):
        s.fd=socket.socket(31,socket.SOCK_SEQPACKET,0);f=s.fd.fileno()
        def at(mac):return _addr(31,0,(ctypes.c_ubyte*6)(*reversed(bytes.fromhex(mac.replace(':','')))),4,1)
        a=at('00:00:00:00:00:00')
        if _libc.bind(f,ctypes.byref(a),ctypes.sizeof(a)):raise PanelError('bind: '+os.strerror(ctypes.get_errno()))
        s.fd.setblocking(False);a=at(s.mac)
        if _libc.connect(f,ctypes.byref(a),ctypes.sizeof(a)) and ctypes.get_errno()!=115:raise PanelError('connect: '+os.strerror(ctypes.get_errno()))
        if not select.select([],[s.fd],[],secs)[1]:s.close();raise PanelError('no panel: off, far away, or the phone app holds it')
        e=s.fd.getsockopt(socket.SOL_SOCKET,socket.SO_ERROR)
        if e:s.close();raise PanelError('connect: '+os.strerror(e))
        r=s._ask(b'\x02'+struct.pack('<H',512),3);s.mtu=min(512,struct.unpack('<H',r[1:3])[0])
        s.wh=s.nh=None;h=1                                      # where to write, where it answers
        while h<0xFFFF:
            r=s._ask(b'\x08'+struct.pack('<HHH',h,0xFFFF,0x2803),9,ok=(1,))
            if r[0]==1:break
            n=r[1]
            for i in range(2,len(r)-n+1,n):
                d,_,v=struct.unpack('<HBH',r[i:i+5]);u=r[i+5:i+n]
                if len(u)==2:
                    u=struct.unpack('<H',u)[0]
                    if u==0xA0AD:s.wh=v
                    if u==0xF0AD:s.nh=v
                h=d+1
        if not s.wh or not s.nh:s.close();raise PanelError('this is no P0AD panel')
        s._ask(b'\x12'+struct.pack('<HH',s.nh+1,1),0x13)
        for _ in range(3):                                      # the greeting; without it the panel hears nothing else
            s._write(frame(0,b'CCHIP'));r=s._reply(0,1.5)
            if r:break
        else:s.close();raise PanelError('no answer to the greeting')
        s._write(frame(1,b'CCHIP'+bytes([r[5]^0x24,r[6]^0x4C])));r=s._reply(1,3)
        if not r or r[5]!=0:s.close();raise PanelError('the panel refused the greeting')
        s._write(frame(0x10,b'\x01'));r=s._reply(0x10,3)
        if not r:s.close();raise PanelError('no status')
        s.info=dict(on=r[0]==1,w=r[1],h=r[2],mode=r[3],brightness=r[6],flip=r[7],flags=r[8],group=r[9],more=r[10],raw=r.hex())
        if (s.info['w'],s.info['h'])!=(s.W,s.H):w=s.info;s.close();raise PanelError('another size: %(w)dx%(h)d'%w)
        return s
    def close(s):
        if s.fd:s.fd.close()
        s.fd=None
    def _send(s,b):
        t=time.time()+5
        while True:
            try:s.fd.send(b);return
            except BlockingIOError:
                if time.time()>t:raise PanelError('the line is stuck')
                select.select([],[s.fd],[],.5)
            except OSError as e:s.close();raise PanelError('line lost: %s'%e)
    def _read(s,secs):
        if not s.fd:raise PanelError('not connected')
        if not select.select([s.fd],[],[],max(0,secs))[0]:return None
        try:b=s.fd.recv(600)
        except OSError as e:s.close();raise PanelError('line lost: %s'%e)
        if not b:s.close();raise PanelError('line lost')
        if b[0]==0x1B:
            if struct.unpack('<H',b[1:3])[0]==s.nh:
                if s.log:s.log('<',b[3:])
                s.box.append(b[3:])
            return b''
        if b[0]==0x02:s._send(b'\x03'+struct.pack('<H',512));return b''
        if b[0]==0x1D:s._send(b'\x1e');return b''
        return b
    def _ask(s,b,want,ok=()):
        s._send(b);t=time.time()+6
        while time.time()<t:
            r=s._read(t-time.time())
            if r and (r[0]==want or r[0] in ok):return r
            if r and r[0]==1:raise PanelError('ATT error '+r.hex())
        raise PanelError('no answer')
    def _write(s,b):
        if s.log:s.log('>',b)
        for i in range(0,len(b),s.mtu-3):s._send(b'\x52'+struct.pack('<H',s.wh)+b[i:i+s.mtu-3])
    def _take(s,test,secs):
        t=time.time()+secs
        while True:
            for i,b in enumerate(s.box):
                if test(b):return s.box.pop(i)
            if time.time()>=t:return None
            s._read(t-time.time())
    def _reply(s,cmd,secs=3):
        b=s._take(lambda b:b[0]==0xA1 and b[1]==cmd and crc(b[:-2])==b[-2:],secs);return b and b[3:-2]
    def _stream(s,cmd,data,secs=4):                             # anything longer than a frame: pieces, and the panel says when it has them
        st=bytes([cmd])+struct.pack('<I',len(data))+data;n=min(s.mtu-3,247)-11;P=[st[i:i+n] for i in range(0,len(st),n)]
        s.session=(s.session+1)%500;s.box=[];g=max(1,s.info.get('group') or 4);i=0;t=time.time()+10
        while i<len(P) and time.time()<t:
            for k in range(i,min(i+g,len(P))):s._write(b'\xa2'+struct.pack('<HHHH',s.session,len(P),k+1,len(P[k]))+P[k]+crc(P[k]))
            i=min(i+g,len(P));last=i>=len(P)                    # the last group is answered twice: 'go on' and 'done'. Only 'done' counts, or the next picture comes too early
            r=s._take(lambda b:b[0]==0xA4 or (b[0]==0xA1 and b[1]==cmd if last else b[0]==0xA3),secs)
            if r is None:return False
            if last and r[0]==0xA1:return r[3]==1
            if r[0]==0xA4 and len(r)>11 and r[9]==1:i=struct.unpack('<H',r[10:12])[0]-1
        return i>=len(P)
    # ---- what it can do
    def version(s):s._write(frame(0x41,b'\x01'));r=s._reply(0x41);return r and(('%d.%d.%d'%tuple(r)) if len(r)==3 else r.decode('ascii','replace').strip('\0'))
    def brightness(s,v):s._write(frame(0x13,bytes([max(1,min(100,int(v)))])));return s._reply(0x13) is not None
    def power(s,on):s._write(frame(0x11,bytes([1 if on else 0])));return s._reply(0x11) is not None
    def clear(s):s._write(frame(0x02,b'\x01'));return s._reply(0x02) is not None
    def clock(s,style=1,h24=False,date=True,rgb=(255,255,255)):
        if not 0<=style<=9:raise PanelError('clock styles are 0 to 9')
        s._write(frame(0x0D,bytes([style,h24,date])+bytes(rgb)));return s._reply(0x0D) is not None
    def draw(s,rgb):
        if len(rgb)!=s.W*s.H*3:raise PanelError('a picture is %d bytes'%(s.W*s.H*3))
        pal,idx={},bytearray()
        for i in range(0,len(rgb),3):
            c=rgb[i:i+3];k=pal.get(c)
            if k is None:
                if len(pal)>=255:raise PanelError('at most 255 colours')
                k=pal[c]=len(pal)
            idx.append(k)
        return s._stream(0x26,struct.pack('<HHB',s.W,s.H,len(pal))+b''.join(pal)+bytes(idx))
    def rect(s,x1,y1,x2,y2,rgb,wait=True):                      # a filled box, both corners included; the picture stays as it is around it
        if not(0<=x1<=x2<s.W and 0<=y1<=y2<s.H):raise PanelError('outside the panel')
        s._write(frame(0x03,bytes(rgb)+bytes([x1,y1,x2,y2])));return not wait or s._reply(0x03) is not None
    # ---- things the panel keeps, by name, and plays by itself. Writing wears its memory: send a file once, then only show it
    @staticmethod
    def _name(n):
        n=n.encode('ascii')
        if not 1<=len(n)<=8 or not n.isalnum():raise PanelError('a name is 1 to 8 letters and digits')  # with 10 it does not find its files again, with 12 it crashes
        return bytes([len(n)])+n
    def has(s,name):s._write(frame(0x09,s._name(name)));r=s._reply(0x09);return bool(r and r[0]==1)
    def forget(s,name):s._write(frame(0x08,s._name(name)));return s._reply(0x08) is not None
    def space(s):s._write(frame(0x23,b'\x01'));r=s._reply(0x23);return r and r.hex()
    def keep(s,name,data):
        if not data.startswith((b'GIF89a',b'\x89PNG')) or len(data)>200000:raise PanelError('GIF or PNG, at most 200 KB')
        return s._stream(0x07,s._name(name)+data,20)
    def text_file(s,name,glyphs):                               # letters as (width, rows as whole numbers, 16 of them)
        if not 1<=len(glyphs)<=100:raise PanelError('text')
        f=bytearray()
        for w,rows in glyphs:
            n=(w+7)//8;f+=bytes([1,w,len(rows),1])
            for r in rows:f+=(r<<(n*8-w)).to_bytes(n,'big')
        s.forget(name);return s._stream(0x07,s._name(name)+bytes(f),8)
    def text_show(s,name,colors,mode=1,speed=40,gap=1):          # a colour for every letter; the panel moves them by itself: mode 1 runs to the left
        if not 0<=mode<=2 or not 1<=speed<=100:raise PanelError('text')
        R=[]
        for i,c in enumerate(colors):
            if R and R[-1][2]==c:R[-1][1]=i
            else:R.append([i,i,c])
        runs=b''.join(bytes([a,b])+bytes(c) for a,b,c in R)
        v=b'\x02'+struct.pack('<H',len(runs))+runs+bytes([3,1,0,4,1,gap,5,1,mode,6,1,speed,7,1,0,8,1,0,9,1,0,10,1,0,11])+s._name(name)
        if len(v)>240:return s._stream(0x0A,v)
        s._write(frame(0x0A,v));r=s._reply(0x0A,4);return bool(r and r[0]==1)
    def gif(s,name,ms=80):s._write(frame(0x0C,b'\x01'+s._name(name)+b'\x03\x02'+struct.pack('<H',max(0,min(1050,ms)))));r=s._reply(0x0C);return bool(r and r[0]==1)
if __name__=='__main__':
    import sys
    say=(lambda d,b:print(d,b[:40].hex(),'...' if len(b)>40 else '',len(b))) if '-v' in sys.argv else None
    p=Panel(os.environ['PANEL'],say);t=time.time();p.open();print('connected in %.1f s, mtu %d'%(time.time()-t,p.mtu),p.info);print('firmware',p.version())
    for f in [a for a in sys.argv[1:] if a!='-v']:
        t=time.time();print(f,'drawn' if p.draw(open(f,'rb').read()) else 'NOT drawn','%.2f s'%(time.time()-t))
    p.close()
