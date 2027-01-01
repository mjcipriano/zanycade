import glob,re,os,json,collections,difflib,subprocess,xml.etree.ElementTree as E,unicodedata
from where import W,L
REPO=dict(arcade=['MAME','FBNeo_-_Arcade_Games'],neogeo=['SNK_-_Neo_Geo','FBNeo_-_Arcade_Games','MAME'],snes=['Nintendo_-_Super_Nintendo_Entertainment_System'],sfc=['Nintendo_-_Super_Nintendo_Entertainment_System'],nes=['Nintendo_-_Nintendo_Entertainment_System'],famicom=['Nintendo_-_Nintendo_Entertainment_System'],genesis=['Sega_-_Mega_Drive_-_Genesis'],megadrive=['Sega_-_Mega_Drive_-_Genesis'],mastersystem=['Sega_-_Master_System_-_Mark_III'],gamegear=['Sega_-_Game_Gear'],sega32x=['Sega_-_32X'],tg16=['NEC_-_PC_Engine_-_TurboGrafx_16'],pcengine=['NEC_-_PC_Engine_-_TurboGrafx_16'],gb=['Nintendo_-_Game_Boy'],gbc=['Nintendo_-_Game_Boy_Color'],gba=['Nintendo_-_Game_Boy_Advance'],atari2600=['Atari_-_2600'],atari7800=['Atari_-_7800'],psx=['Sony_-_PlayStation'],psp=['Sony_-_PlayStation_Portable'],pspminis=['Sony_-_PlayStation_Portable'],dreamcast=['Sega_-_Dreamcast'])
REPO['sg-1000']=['Sega_-_SG-1000']
def bare(n):return re.sub(r'\s*[\(\[].*?[\)\]]','',n.split(' / ')[0]).strip() or n
def key(n):
    n=unicodedata.normalize('NFD',n);n=''.join(c for c in n if not unicodedata.combining(c)).lower().replace('&','and').replace('_and_','and')
    n=re.sub(r"^(the|a) |, the\b|\bthe\b",'',n);return re.sub('[^a-z0-9]','',n)
def unq(l):
    l=l.strip();return subprocess.list2cmdline([]) or (l[1:-1].encode().decode('unicode_escape').encode('latin1').decode('utf8','replace') if l[:1]=='"' else l)
IX={};FULL={}
for t in glob.glob(W+'trees/*.txt'):
    r=os.path.basename(t)[:-4];a=collections.defaultdict(list);f={}
    for l in open(t):
        p=unq(l);n=os.path.basename(p)[:-4];a[key(bare(n.replace('_',' ') if r not in('x',) else n))].append(p);f[re.sub('[^a-z0-9]','',n.lower())]=p
    IX[r]=a;FULL[r]=f
G={}
order=['arcade','neogeo','snes','nes','genesis','tg16','psx','sfc','megadrive','gba','gbc','gb','famicom','mastersystem','gamegear','pcengine','atari7800','atari2600','sg-1000','sega32x','dreamcast','psp','pspminis']
miss=[];how=collections.Counter()
for s in order:
    try:r=E.parse(L+s+'/gamelist.xml').getroot()
    except Exception as e:print(s,e);continue
    for g in r.findall('game'):
        n=(g.findtext('name') or '').strip();stem=os.path.splitext(os.path.basename(g.findtext('path') or ''))[0]
        if not n:continue
        b=bare(n).upper();
        if b in G:continue
        got=None
        for rp in REPO.get(s,[]):
            for cand in(n,stem):
                q=re.sub('[^a-z0-9]','',re.sub(r'[&*/:`<>?\\|"]','_',cand).lower())
                if q in FULL[rp]:got=(rp,FULL[rp][q],'full');break
                k=key(bare(cand))
                if k and k in IX[rp]:got=(rp,sorted(IX[rp][k],key=lambda p:('USA' not in p and 'World' not in p,'Beta' in p or 'Proto' in p or 'Hack' in p,len(p)))[0],'name');break
            if got:break
        if not got:
            for rp in REPO.get(s,[]):
                k=key(bare(n));c=difflib.get_close_matches(k,IX[rp].keys(),1,.88) if len(k)>5 else []
                if not c and len(k)>7:c=[x for x in IX[rp] if x.startswith(k) or len(x)>7 and k.startswith(x)][:1]
                if c:got=(rp,IX[rp][c[0]][0],'near');break
        if got:G[b]=dict(sys=s,repo=got[0],path=got[1],how=got[2],genre=g.findtext('genre') or '');how[got[2]]+=1
        else:miss.append((s,n))
json.dump(G,open(W+'match.json','w'),indent=0);json.dump(miss,open(W+'miss.json','w'))
print(len(G),'matched',dict(how),len(miss),'missing',collections.Counter(s for s,_ in miss));print(miss[:60])
print([ (b,g['path'][12:60]) for b,g in G.items() if g['how']=='near'][:30])
