import json,os,hashlib,sys,urllib.request,urllib.parse,time,posixpath
from concurrent.futures import ThreadPoolExecutor
from where import W;G=json.load(open(W+'match.json'));os.makedirs(W+'snap',exist_ok=True);t0=time.time()
def name(b):return hashlib.sha1(b.encode()).hexdigest()[:12]
def get(b):
    o=W+'snap/'+name(b)+'.png'
    if os.path.exists(o):return 'there'
    if time.time()-t0>105:return 'later'
    r,p=G[b]['repo'],G[b]['path']
    for _ in range(6):
        u='https://raw.githubusercontent.com/libretro-thumbnails/%s/HEAD/%s'%(r,urllib.parse.quote(p))
        try:d=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read()
        except Exception as e:
            if getattr(e,'code',0)==404:return '404'
            time.sleep(1);continue
        if d[:4]==b'\x89PNG':open(o+'.new','wb').write(d);os.replace(o+'.new',o);return 'ok'
        if len(d)<400:p=posixpath.normpath(posixpath.join(posixpath.dirname(p),d.decode('utf8','replace').strip()));continue      # a link to another picture
        return 'odd'
    return 'failed'
with ThreadPoolExecutor(12) as x:R=list(x.map(get,G))
import collections;print(collections.Counter(R));print([b for b,r in zip(G,R) if r in('404','odd','failed')][:20])
