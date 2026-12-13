import ctypes as C, sys, struct, zlib
# Legacy DispmanX snapshot only: no display mode changes or visible elements.
b=C.CDLL('/opt/vc/lib/libbcm_host.so')
u=C.c_uint32;i=C.c_int32
class Rect(C.Structure): _fields_=[('x',i),('y',i),('width',i),('height',i)]
for name,args,ret in [
 ('bcm_host_init',[],None),('vc_dispmanx_display_open',[u],u),
 ('vc_dispmanx_resource_create',[i,u,u,C.POINTER(u)],u),
 ('vc_dispmanx_snapshot',[u,u,i],i),
 ('vc_dispmanx_resource_read_data',[u,C.POINTER(Rect),C.c_void_p,u],i),
 ('vc_dispmanx_resource_delete',[u],i),('vc_dispmanx_display_close',[u],i)]:
 f=getattr(b,name);f.argtypes=args;f.restype=ret
b.bcm_host_init();display=b.vc_dispmanx_display_open(0);resource=0
if not display: raise RuntimeError('Cannot open display')
try:
 w,h=640,360;pitch=w*3;handle=u()
 resource=b.vc_dispmanx_resource_create(5,w,h,C.byref(handle))
 if not resource:raise RuntimeError('Cannot allocate snapshot resource')
 if b.vc_dispmanx_snapshot(display,resource,0):raise RuntimeError('Snapshot failed')
 buf=C.create_string_buffer(pitch*h);rect=Rect(0,0,w,h)
 if b.vc_dispmanx_resource_read_data(resource,C.byref(rect),buf,pitch):raise RuntimeError('Read failed')
 raw=b''.join(b'\0'+buf.raw[y*pitch:(y+1)*pitch] for y in range(h))
 def chunk(t,d):return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
 png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(raw))+chunk(b'IEND',b'')
 sys.stdout.buffer.write(png)
finally:
 if resource:b.vc_dispmanx_resource_delete(resource)
 b.vc_dispmanx_display_close(display)
