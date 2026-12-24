#!/usr/bin/env python3
"""Losslessly recompress rendered PNGs in a new build; every pixel is compared before replacing."""
from concurrent.futures import ProcessPoolExecutor
import io,os,sys
from pathlib import Path
from PIL import Image

def compress(path):
    before=path.stat().st_size;im=Image.open(path);im.load();b=io.BytesIO();im.save(b,'PNG',compress_level=6);raw=b.getvalue()
    again=Image.open(io.BytesIO(raw))
    if again.mode!=im.mode or again.size!=im.size or again.tobytes()!=im.tobytes():raise ValueError('Pixels changed: '+path.name)
    if len(raw)<before:
        tmp=path.with_suffix('.tmp');tmp.write_bytes(raw);os.replace(tmp,path)
    return before,path.stat().st_size
if __name__=='__main__':
    folder=Path(sys.argv[1])
    if (folder/'asset-hashes.json').exists():raise SystemExit('Already packaged; released builds are immutable')
    with ProcessPoolExecutor(4) as ex:r=list(ex.map(compress,sorted(folder.glob('*-play.png'))+sorted(folder.glob('*-help.png'))))
    print(len(r),'images',sum(a for a,_ in r)//2**20,'MB ->',sum(b for _,b in r)//2**20,'MB')
