#!/usr/bin/env python3
"""panel/library.json from tools/panel_library.txt: a drawing for nearly every game.   python3 tools/build_panel_library.py
The text: '= NAME' for every game that gets the next drawing (capitals, without what stands in brackets), then its rows, one letter per lamp
(colours: panel_icons.py). Rows shared by the left and right half are written out. Everything drawn by hand for this cabinet."""
import collections,json,os,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path[:0]=[R+'/tools',R+'/panel']
import panel_icons as Q
GREY='kdanestmw';NAME=dict(r='red',o='orange',y='gold',g='green',c='cyan',l='cyan',b='blue',v='violet',p='pink',w='white',m='green',e='red',n='orange',t='gold',s='orange',a='white',d='white')
def tint(rows):                                                 # the letters beside it take its strongest colour
    c=collections.Counter(x for r in rows for x in r if x in Q.PAL);n=sum(c.values());best=[(v,k) for k,v in c.items() if k not in GREY]
    if best and max(best)[0]>n*.12:return NAME[max(best)[1]]
    return NAME[max((v,k) for k,v in c.items() if k!='k')[1]]
def read(f):
    L=[];names=[];rows=[]
    for l in open(f,encoding='utf-8'):
        l=l.rstrip('\n')
        if l.startswith('= '):
            if rows:L.append((names,rows));names,rows=[],[]
            names.append(l[2:])
        elif l:assert set(l)<=set(Q.PAL)|{'.'},l;rows.append(l)
    return L+[(names,rows)]
def main():
    L=read(R+'/tools/panel_library.txt');A=[];N={}
    for names,rows in L:
        assert len(rows)<=16 and len({len(r) for r in rows})==1 and len(rows[0])<=20,names
        for n in names:assert n not in N,n;N[n]=len(A)
        A.append(['/'.join(rows),tint(rows)])
    json.dump(dict(art=A,names=N),open(R+'/panel/library.json','w'),separators=(',',':'),ensure_ascii=True);print(len(A),'drawings for',len(N),'names,',os.path.getsize(R+'/panel/library.json'),'bytes')
if __name__=='__main__':main()
