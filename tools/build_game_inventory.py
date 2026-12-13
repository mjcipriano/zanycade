#!/usr/bin/env python3
"""Build a public, metadata-only inventory from private read-only capture files."""
import argparse
import collections
import csv
import html
import json
import posixpath
from pathlib import Path

p=argparse.ArgumentParser()
p.add_argument('capture',type=Path)
p.add_argument('--output',type=Path,default=Path('inventory'))
a=p.parse_args()
files=[json.loads(s) for s in (a.capture/'rom-files.jsonl').read_text().splitlines()]
inv=json.loads((a.capture/'inventory.json').read_text())
meta=json.loads((a.capture/'game-metadata.json').read_text())
root='/home/pi/RetroPie/roms/'
def relative(path, system=''):
    if path.startswith(root): return posixpath.normpath(path[len(root):])
    if path.startswith('/'): return None
    return posixpath.normpath(posixpath.join(system,path))
statuses=json.loads((a.capture/'game-reference-status.json').read_text())
metadata={relative(g['path'],g['system']):g for g in meta['games']}
for key,g in list(metadata.items()):
    canonical=statuses.get(key,{}).get('canonical',key)
    if canonical not in metadata: metadata[canonical]=g
# The per-user system definition replaces the global definition as a whole.
user=[s for s in inv['systems'] if s['source']!='/etc/emulationstation/es_systems.cfg']
systems=user or inv['systems']
roots={s['path'][len(root):].rstrip('/'):s for s in systems if s['path'].startswith(root)}
members=collections.defaultdict(list)
for name, paths in meta['collections'].items():
    for path in paths:
        key=relative(path)
        if key is not None: members[key].append(name)
rows=[]
for f in files:
    folder=f['path'].split('/')[0]
    system=roots.get(folder)
    ext=Path(f['path']).suffix.lower()
    if not system or ext not in system['extension'].lower().split(): continue
    g=metadata.get(f['path'],{})
    rows.append({'system':system['name'],'title':g.get('name') or Path(f['path']).stem,
                 'path':f['path'],'bytes':f['bytes'],'players':g.get('players',''),
                 'genre':g.get('genre',''),'collections':sorted(set(members[f['path']])),
                 'listed':bool(g),'symlink':bool(f.get('symlink'))})
rows.sort(key=lambda r:(r['system'],r['title'].casefold(),r['path']))
actual={f['path'] for f in files}
stale=[{'system':g['system'],'path':key,'title':g['name']} for key,g in metadata.items() if key and not statuses.get(key,{}).get('exists',key in actual)]
a.output.mkdir(parents=True,exist_ok=True)
data={'date':'2026-12-13','definition':'Existing files matching the configured system extensions, recursively; not unique or tested playable games. Includes BIOS archives, duplicate versions and launch scripts where extensions match.',
      'games':rows,'gamelist_records_without_file':stale}
(a.output/'games.json').write_text(json.dumps(data,indent=2)+'\n')
with (a.output/'games.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader()
    for r in rows:w.writerow({**r,'collections':'; '.join(r['collections'])})
counts=collections.Counter(r['system'] for r in rows)
(a.output/'README.md').write_text('''# Game library inventory

Snapshot: **13 December 2026**. [Searchable inventory](games.html) · [CSV](games.csv) · [JSON](games.json).

The HTML file is self-contained: download it and open it in a browser. GitHub's file view displays its source. CSV and JSON contain the same installed-file rows; JSON additionally lists game-list records whose referenced file was absent.

Mike curated the library to keep it approachable: mostly best-of games, with three- and four-player games added. He recalls that the starting image may have contained no ROMs. The original image and exact import history are unverified; the installed selection must not be attributed wholesale to an image distributor.

Counts below are files matching the current EmulationStation system extensions, including subfolders. They are **not unique-title or playability counts**. BIOS/dependency ZIPs, alternate revisions, older custom builds, and launch scripts can match. Scraped titles/player counts are metadata, not hardware-tested facts; player counts can include alternating play. Collection membership is preserved even for collections not enabled in the menu. Files without metadata use the filename as their title.

'''+f'**{len(rows):,} matching files across {len(counts)} configured systems.** {len(stale)} game-list records reference files absent on the Pi after resolving directory aliases. No ROM contents or BIOS payloads are published.\n\n| System | Matching files |\n|---|---:|\n'+''.join(f'| {k} | {v:,} |\n' for k,v in sorted(counts.items()))+'\nSee [setup and themes](../docs/RETROPIE_CUSTOMIZATIONS.md), [custom-game versions](../docs/INSTALLED_GAMES.md), and [cabinet photographs](../media/README.md).\n')
def cell(value):
    return html.escape(str(value)).replace('|','&#124;').replace('\n',' ')
(a.output/'systems').mkdir(exist_ok=True)
for system in sorted(counts):
    selected=[r for r in rows if r['system']==system]
    text=f'# {system} installed files\n\n[All systems](../README.md) · Snapshot: 13 December 2026.\n\nMatching files, not unique or tested playable games. Players are scraped metadata; blank values are unknown.\n\n| Title | File | Players | Saved collections |\n|---|---|---|---|\n'
    text+=''.join('| '+ ' | '.join(cell(v) for v in [r['title'],r['path'],r['players'] or 'Unknown',', '.join(r['collections'])])+' |\n' for r in selected)
    (a.output/'systems'/f'{system}.md').write_text(text)
index=a.output/'README.md'
s=index.read_text()
for system,count in counts.items():
    s=s.replace(f'| {system} | {count:,} |',f'| [{system}](systems/{system}.md) | {count:,} |')
index.write_text(s)
payload=json.dumps(rows).replace('<','\\u003c')
page='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Zanycade game inventory</title>
<style>body{font:16px system-ui;background:#101722;color:#e5edf8;margin:0;padding:clamp(16px,4vw,60px)}h1{font-size:2.5rem;margin-bottom:8px}a{color:#80d7ff}p{max-width:85ch;line-height:1.6}input,select{padding:12px;background:#202d40;color:white;border:1px solid #627791;border-radius:6px;margin:6px 12px 6px 0}table{border-collapse:collapse;width:100%;font-size:14px}th,td{text-align:left;padding:12px;border-bottom:1px solid #304057;vertical-align:top}th{color:#80d7ff}small{color:#a8bad0}td:nth-child(2){min-width:180px}.scroll{overflow:auto}label{display:inline-block}button{padding:10px;margin:12px;background:#b4e9ff;border:0;border-radius:5px}code{overflow-wrap:anywhere}</style>
<h1>Zanycade game library</h1><small>Installed-file inventory · 13 December 2026</small>
<p>A curated best-of library with an emphasis on three- and four-player games. Browse installed files, recorded player counts, and saved collections alongside the cabinet's custom games.</p>
<p>Rows are matching files, not unique or tested playable games. Dependencies, BIOS archives and alternate versions may appear. Player counts come from scraped metadata and may describe alternating play. Collections include saved lists that are not currently enabled.</p>
<p><a href="../docs/RETROPIE_CUSTOMIZATIONS.md">Setup, themes and controls</a> · <a href="games.csv">Download CSV</a> · <a href="games.json">Download JSON</a></p>
<label>Search<br><input id="query" type="search" placeholder="Title or filename"></label><label>System<br><select id="system"><option value="">All systems</option></select></label><label>Collection<br><select id="collection"><option value="">All collections</option></select></label>
<p id="count" aria-live="polite"></p><div class="scroll"><table><thead><tr><th>System</th><th>Game / file</th><th>Players (metadata)</th><th>Collections</th></tr></thead><tbody id="rows"></tbody></table></div><button id="previous">Previous</button><span id="page"></span><button id="next">Next</button>
<script id="data" type="application/json">PAYLOAD</script><script>
const data=JSON.parse(document.getElementById('data').textContent), $=id=>document.getElementById(id);let page=0,filtered=[];
for(const [id,values] of [['system',data.map(r=>r.system)],['collection',data.flatMap(r=>r.collections)]])for(const v of [...new Set(values)].sort()) {const o=document.createElement('option');o.value=v;o.textContent=v;$(id).append(o);}
function render(){const q=$('query').value.toLowerCase();filtered=data.filter(r=>(!$('system').value||r.system===$('system').value)&&(!$('collection').value||r.collections.includes($('collection').value))&&(`${r.title} ${r.path}`.toLowerCase().includes(q)));const pages=Math.max(1,Math.ceil(filtered.length/100));page=Math.min(page,pages-1);$('rows').replaceChildren();for(const r of filtered.slice(page*100,(page+1)*100)){const tr=document.createElement('tr');for(const text of [r.system,`${r.title}\n${r.path}${r.listed?'':' (no game-list metadata)'}`,r.players||'Unknown',r.collections.join(', ')]){const td=document.createElement('td');td.textContent=text;td.style.whiteSpace='pre-line';tr.append(td);}$('rows').append(tr);}$('count').textContent=`${filtered.length.toLocaleString()} matching files of ${data.length.toLocaleString()}`;$('page').textContent=`Page ${page+1} of ${pages}`;$('previous').disabled=page===0;$('next').disabled=page>=pages-1;}
for(const id of ['query','system','collection'])$(id).addEventListener('input',()=>{page=0;render()});$('previous').onclick=()=>{page--;render()};$('next').onclick=()=>{page++;render()};render();
</script></html>'''
(a.output/'games.html').write_text(page.replace('PAYLOAD',payload))
print(json.dumps({'files':len(rows),'systems':dict(counts),'missing_references':len(stale)}))
