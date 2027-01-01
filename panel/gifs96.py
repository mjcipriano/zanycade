"""GIFs the way the panel wants them: it shows every picture equally long, whatever the file says, and was seen to stumble over files of other
programs, which leave out pictures that look the same. So: every picture, always the whole of it, one table of colours, nothing see-through."""
import struct
def lzw(idx,bits):
    out=bytearray();acc=n=0;clear=1<<bits;end=clear+1;D={};nxt=end+1;size=bits+1
    def put(c):
        nonlocal acc,n
        acc|=c<<n;n+=size
        while n>=8:out.append(acc&255);acc>>=8;n-=8
    put(clear);p=idx[0]
    for c in idx[1:]:
        k=(p,c);q=D.get(k)
        if q is not None:p=q;continue
        put(p)
        if nxt<4096:
            D[k]=nxt
            if nxt==1<<size and size<12:size+=1
            nxt+=1
        else:put(clear);D={};nxt=end+1;size=bits+1
        p=c
    put(p);put(end)
    if n:out.append(acc&255)
    return bytes(out)
def gif(frames,w=96,h=16,ms=70):
    """frames: RGB bytes of w*h*3 each, together at most 256 colours"""
    table={}
    idx=[]
    for f in frames:
        assert len(f)==w*h*3
        idx.append([table.setdefault(f[i:i+3],len(table)) for i in range(0,len(f),3)])
    if len(table)>256:raise ValueError('too many colours: %d'%len(table))
    bits=max(2,(len(table)-1).bit_length());pal=b''.join(table);pal+=bytes(3*(1<<bits)-len(pal))
    o=bytearray(b'GIF89a'+struct.pack('<HHBBB',w,h,0x80|0x70|(bits-1),0,0)+pal+b'\x21\xff\x0bNETSCAPE2.0\x03\x01\0\0\0')
    for f in idx:
        d=lzw(f,bits);o+=b'\x21\xf9\x04\x04'+struct.pack('<H',ms//10)+b'\0\0\x2c'+struct.pack('<HHHHB',0,0,w,h,0)+bytes([bits])
        for i in range(0,len(d),255):o+=bytes([len(d[i:i+255])])+d[i:i+255]
        o+=b'\0'
    return bytes(o+b';')
