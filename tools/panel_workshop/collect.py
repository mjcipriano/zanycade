import glob,json,sys,os,collections
import chk
from where import REPO as R
os.environ['PANEL_KEEP']='/tmp/none'
import zanypanel as Z
D={};B=[]
for f in sorted(glob.glob(chk.W+'draw/s*.txt')+glob.glob(chk.W+'draw/nopic.txt')+glob.glob(chk.W+'draw/z*.txt')):      # z: later corrections win
    d,b=chk.read(f);D.update(d);B+=[os.path.basename(f)+': '+x for x in b]
inv={tuple(v):k for k,v in chk.OWN.items()};out=[];seen=set();same=collections.Counter()
for i,r in sorted(D.items()):
    if len(r)>16 or len(r[0])>20:continue
    N=[]
    for n in chk.P[i]['all']:
        n=Z.clean(Z.Desk.bare(n)).upper()
        if n not in seen:seen.add(n);N.append(n)
    if N:out.append('\n'.join('= '+n for n in N)+'\n'+'\n'.join(r)+'\n')
    if tuple(r) in inv:same[inv[tuple(r)]]+=1
open(R+'tools/panel_library.txt','w').write('\n'.join(out));miss=[i for i in chk.P if i not in D]
print(len(D),'of',len(chk.P),'drawn;',len(B),'mistakes in the form;',sum(same.values()),'ready-made',dict(same));print('\n'.join(B[:20]));print('missing',len(miss),miss[:30])
