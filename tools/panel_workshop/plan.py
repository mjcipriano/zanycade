import json
from sheet import sheets,W
C=json.load(open(W+'clusters.json'));N=json.load(open(W+'names.json'))
L=[]
for k,v in C.items():
    rep=next((b for b in v if N[b]['pic']),v[0]);L.append(dict(id=len(L)+1,key=k,name=rep,all=v,sys=N[rep]['sys'],genre=N[rep]['genre'],pic=N[rep]['pic']))
json.dump(L,open(W+'plan.json','w'),indent=0);P=[x for x in L if x['pic']];print(len(L),len(P))
sheets([(x['id'],x['name']) for x in P],'sheets',5,4,(480,370));print((len(P)+19)//20,'sheets')
import os;os.makedirs('draw',exist_ok=True)
