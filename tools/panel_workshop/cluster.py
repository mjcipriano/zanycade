import json,re,sys,collections
from where import W
import panel_icons as Q
G=json.load(open(W+'match.json'));miss=json.load(open(W+'miss.json'))
from match_names import bare
N=dict(G)
for s,n in miss:
    b=bare(n).upper()
    if b not in N and 'NOT A GAME' not in n.upper() and 'NOTGAME' not in n.upper():N[b]=dict(sys=s,genre='',path=None)
ROM=r'(?: (?:[IVX]{1,4}|\d{1,4}|\'\d\d|\d+(?:ST|ND|RD|TH)|TURBO|PLUS|DELUXE|DX|EX|SPECIAL|SUPER|GOLD|CHAMPIONSHIP|ALPHA|ZERO|PART|REMIX|COLLECTION|THE|NEW|ADVANCE|VS\.?|JR\.?|WORLD|TOURNAMENT|EDITION|ARCADE|CLASSIC|PRO))'
def root(b):
    t=re.sub(r'\s+([:,!?])',r'\1',b);t=re.split(r'(?::| - |~|/)',t)[0].strip();t=re.sub(r'[.!?,]+$','',t);t=re.sub(r"^(?:SUPER|THE|NEW|MEGA|SD|ULTRA) (?=\w{4,} ?\w*)",'',t) if len(t.split())>2 else t
    while True:
        u=re.sub(ROM+'$','',t)
        if u==t or len(u)<4:break
        t=u
    return re.sub('[^A-Z0-9]','',t) or b
rx=[(re.compile(a),k) for a,k in Q.GAMES];have={};C=collections.defaultdict(list)
for b in N:
    k=next((k for r,k in rx if r.search(b)),None)
    if k and k not in('car','ship','sword','robot','skull','glove','pinball','runner','ghost','plane','tank','knight','motorbike','submarine','fire','claw'):have[b]=k;continue
    C[root(b)].append(b)
json.dump(dict(C),open(W+'clusters.json','w'),indent=0);json.dump(have,open(W+'have.json','w'));json.dump({b:dict(sys=v['sys'],genre=v.get('genre',''),pic=bool(v.get('path'))) for b,v in N.items()},open(W+'names.json','w'))
print(len(N),'names;',len(have),'have a character already;',len(C),'drawings for the others');print(sorted(((len(v),k,v[:4]) for k,v in C.items()),reverse=True)[:14]);print(collections.Counter(N[v[0]]['sys'] for v in C.values()))
