#!/usr/bin/env python3
import json,re,hashlib,xml.etree.ElementTree as ET
from pathlib import Path
import argparse
parser=argparse.ArgumentParser(description='Import privately captured configs and pinned upstream reference files; never connects to the cabinet.')
parser.add_argument('evidence_dir', type=Path)
args=parser.parse_args()
p=args.evidence_dir
out=Path(__file__).resolve().parents[1]/'controls';out.mkdir(exist_ok=True)
games=json.loads((out.parent/'inventory/games.json').read_text())['games']
live=json.loads((p/'live-config.json').read_text())
def cfg(s):return dict(re.findall(r'^\s*([\w-]+)\s*=\s*"([^"\n]*)"',s,re.M))
allcfg=cfg(live['/opt/retropie/configs/all/emulators.cfg'])
emus={}; remaps={k:v for k,v in live.items() if k.endswith('.rmp')}
for g in games:
 system=g['system']; path=g['path']; key=re.sub(r'[^a-zA-Z0-9_\-]','','{}_{}'.format(system,Path(path).stem).replace('/','_'))
 old='a'+hashlib.md5((system+'/home/pi/RetroPie/roms/'+path+'\n').encode()).hexdigest()
 scfg=cfg(live.get('/opt/retropie/configs/'+system+'/emulators.cfg',''))
 selection=allcfg.get(old) or allcfg.get(key) or scfg.get('default')
 emus[path]={'configured_emulator':selection,'selection_source':'legacy_rom_override' if allcfg.get(old) else 'rom_override' if allcfg.get(key) else 'system_default' if selection else 'unknown','command_available':selection in scfg if selection else None}
(out/'installed-settings.json').write_text(json.dumps({'captured':'2026-12-13','scope':'Configured runcommand selections, not observed runtime or proof launch scripts use runcommand. Ports with custom launchers require separate review.','games':emus,'remap_files':remaps},indent=2)+'\n')
root=ET.parse(p/'mame2003-plus.xml').getroot(); wanted={Path(g['path']).stem for g in games if g['system'] in ('arcade','neogeo')}
c=(p/'controls.c').read_text(); references={}
for g in root:
 name=g.get('name')
 if name not in wanted:continue
 inp=g.find('input'); func=('a' if name[0].isdigit() else '')+name+'_get_ctrl_name'
 body=re.search(r'const char \*'+re.escape(func)+r'\(int type\)\s*\{(.*?)\n\}',c,re.S)
 labels={}
 if body:
  for n,label in re.findall(r'case IPT_BUTTON(\d+):\s*return\s+(?:BTN\d+\s+)?"([^"\n]+)"\s*;',body.group(1)):
   labels['BUTTON'+n]=label
 references[name]={'description':g.findtext('description'),'clone_of':g.get('cloneof'),'runnable':g.get('runnable'),'input':dict(inp.attrib) if inp is not None else {},'action_labels':labels,'label_function':func if labels else None}
s=json.loads((p/'source.json').read_text());s['controls_url']=s['url'].replace('metadata/mame2003-plus.xml','src/controls.c');s['sha256']={n:hashlib.sha256((p/n).read_bytes()).hexdigest() for n in ['mame2003-plus.xml','controls.c']}
(out/'arcade-reference.json').write_text(json.dumps({'source':s,'interpretation':'Exact ROM shortname XML matches only; action labels from the same-name control function (numeric names prefixed a). No inherited clone labels. Historical reference, not verified installed core bindings or physical buttons.','games':references},indent=2)+'\n')
if not (out/'game-controls.overrides.json').exists():
 (out/'game-controls.overrides.json').write_text(json.dumps({'schema_version':1,'games':{}},indent=2)+'\n')
print('Reference entries',len(references),'with action labels',sum(bool(r['action_labels']) for r in references.values()))
