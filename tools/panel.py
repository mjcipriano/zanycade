#!/usr/bin/env python3
"""The LED panel of the cabinet from another computer of the house (needs Pillow and an ssh login as pi).
  panel.py say Dinner is ready            panel.py show boss 10        panel.py hush | list | how | free [MINUTES]
  panel.py picture CAT.jpg [SECONDS]      any picture, cut to 96x16; GIFs move     --fit: the whole of it, with black beside it     --look OUT.png: only look"""
import io,os,subprocess,sys
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/panel')
HOST=os.environ.get('CABINET','pi@zanycade.local');SSH=['ssh','-o','BatchMode=yes','-o','ConnectTimeout=10']+(['-o','UserKnownHostsFile='+os.environ['CABINET_KNOWN_HOSTS']] if os.environ.get('CABINET_KNOWN_HOSTS') else [])
def far(words,data=None):
    from shlex import quote
    return subprocess.run(SSH+[HOST,' '.join(map(quote,words)) if not isinstance(words,str) else words],input=data).returncode
def convert(path,fit=False,most=120):
    from PIL import Image,ImageOps,ImageSequence
    from gifs96 import gif
    im=Image.open(path);raw=[];ms=0
    for k,f in enumerate(ImageSequence.Iterator(im)):
        raw.append(ImageOps.exif_transpose(f).convert('RGBA'));ms+=f.info.get('duration',70) or 70
        if k>=999:break
    ms=ms/len(raw) if len(raw)>1 else 70
    step=max(1,-(-len(raw)//most));raw=raw[::step];F=[]
    for f in raw:
        b=Image.new('RGBA',f.size,(0,0,0,255));b.alpha_composite(f);b=b.convert('RGB')
        F.append(ImageOps.pad(b,(96,16),Image.LANCZOS) if fit else ImageOps.fit(b,(96,16),Image.LANCZOS))
    sheet=Image.new('RGB',(96,16*len(F)));[sheet.paste(f,(0,16*i)) for i,f in enumerate(F)];sheet=sheet.quantize(128,dither=0).convert('RGB')
    F=[sheet.crop((0,16*i,96,16*i+16)) for i in range(len(F))];ms=int(max(30,min(1000,ms*step)))
    return gif([f.tobytes() for f in F],ms=ms),ms
def main():
    a=sys.argv[1:]
    if not a or a[0] in('-h','--help'):print(__doc__);return 2
    if a[0]!='picture':return far(['/home/pi/zanycade-panel/panel']+a)
    fit='--fit' in a;look=a[a.index('--look')+1] if '--look' in a else None;a=[x for x in a if x not in('--fit','--look',look)]
    b,ms=convert(a[1],fit)
    if look:
        from PIL import Image
        Image.open(io.BytesIO(b)).convert('RGB').resize((960,160),0).save(look);print(len(b),'bytes');return 0
    if len(b)>190000:print('too much movement for the panel: take a shorter one');return 1
    return far('cat > /dev/shm/panel-picture.gif && /home/pi/zanycade-panel/panel gif /dev/shm/panel-picture.gif %g %d'%(float(a[2]) if len(a)>2 else 20,ms),b)
if __name__=='__main__':sys.exit(main())
