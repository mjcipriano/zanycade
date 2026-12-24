#!/usr/bin/env python3
"""Run on the cabinet. Default is plan-only; --apply installs, --restore rolls back.
No emulator is launched, stopped, or sent input. Python 3.7+; standard library only.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import tempfile

CONFIG = Path('/opt/retropie/configs/all/retroarch/config')
OVERLAYS = Path('/opt/retropie/configs/all/retroarch/overlay')

def digest(data):return hashlib.sha256(data).hexdigest()
def atomic(path,data,mode=0o644):
    path.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(prefix='.overlay-',dir=str(path.parent))
    try:
        with os.fdopen(fd,'wb') as f:f.write(data);f.flush();os.fsync(f.fileno())
        os.chmod(tmp,mode);os.replace(tmp,str(path))
    finally:
        if os.path.exists(tmp):os.unlink(tmp)

def merge(old,settings):
    lines=old.decode('utf-8').splitlines(keepends=True);seen=set();out=[]
    for line in lines:
        m=re.match(r'^\s*([a-zA-Z0-9_]+)\s*=',line)
        if m and m[1] in settings:
            if m[1] not in seen:out.append('{} = "{}"\n'.format(m[1],settings[m[1]]));seen.add(m[1])
        else:out.append(line)
    if out and not out[-1].endswith('\n'):out[-1]+='\n'
    for key,value in settings.items():
        if key not in seen:out.append('{} = "{}"\n'.format(key,value))
    return ''.join(out).encode()

def restore(backup):
    receipt=json.loads((backup/'receipt.json').read_text())
    # Check every target before restoring any of them; protect later user edits.
    for item in receipt['targets']:
        path=Path(item['path'])
        if CONFIG.resolve() not in path.resolve().parents:raise ValueError('Invalid restore target')
        if item['existed'] and digest((backup/str(receipt['targets'].index(item))).read_bytes())!=item['before_sha256']:raise ValueError('Backup bytes changed')
        if path.is_symlink() or digest(path.read_bytes())!=item['after_sha256']:raise ValueError('Changed since deployment: '+str(path))
    for i,item in enumerate(receipt['targets']):
        path=Path(item['path'])
        if item['existed']:atomic(path,(backup/str(i)).read_bytes(),item['mode'])
        else:path.unlink()
    print(json.dumps({'restored':len(receipt['targets']),'assets_retained':receipt['destination']},indent=2))

def install(release,apply):
    targets=json.loads((release/'targets.json').read_text())
    hashes=json.loads((release/'asset-hashes.json').read_text())
    if not re.fullmatch(r'[A-Za-z0-9_-]+',targets['release']):raise ValueError('Invalid release name')
    destination=OVERLAYS/'ZanycadeControls'/targets['release']
    required={t['slug']+suffix for t in targets['games'] for suffix in ('.cfg','-play.png','-help.png')}
    if set(hashes)!=required:raise ValueError('Asset inventory differs from targets')
    if destination.exists():raise ValueError('Release destination already exists; use a new version')
    for name,sha in hashes.items():
        if Path(name).name!=name:raise ValueError('Invalid asset name')
        raw=(release/name).read_bytes()
        if digest(raw)!=sha:raise ValueError('Asset hash mismatch: '+name)
        if name.endswith('.png') and (raw[:8]!=b'\x89PNG\r\n\x1a\n' or raw[16:24]!=b'\x00\x00\x07\x80\x00\x00\x04\x38'):raise ValueError('Expected 1920x1080 PNG')
    planned=[];cores={}  # each core library is hashed once per run
    for t in targets['games']:
        core=Path(t['core_library'])
        if core not in cores:cores[core]=digest(core.read_bytes())
        if cores[core]!=t['core_sha256']:raise ValueError('Installed core changed: '+str(core))
        override_name=t.get('override_name',t['slug'])
        if Path(override_name).name!=override_name or override_name in ('','.','..'):raise ValueError('Invalid override name')
        path=CONFIG/t['core_name']/(override_name+'.cfg')
        if CONFIG.resolve() not in path.resolve().parents:raise ValueError('Invalid override path')
        if path.is_symlink():raise ValueError('Refusing symlink override')
        original=OVERLAYS/t.get('original_relative_path','ArcadeBezels/'+t['slug']+'.png')
        if OVERLAYS.resolve() not in original.resolve().parents:raise ValueError('Invalid original bezel path')
        if digest(original.read_bytes())!=t['original_sha256']:raise ValueError('Original bezel changed')
        old=path.read_bytes() if path.exists() else b''
        settings={'input_overlay':str(destination/(t['slug']+'.cfg')),'input_overlay_enable':'true','input_overlay_opacity':'1.000000','input_overlay_auto_rotate':'false','input_overlay_next_btn':'5'}
        new=merge(old,settings)
        planned.append((path,old,new,path.exists(),path.stat().st_mode&0o777 if path.exists() else 0o644))
    if len({str(item[0]) for item in planned})!=len(planned):raise ValueError('Duplicate override target')
    if not apply:
        print(json.dumps({'plan_only':True,'destination':str(destination),'targets':[str(x[0]) for x in planned],'asset_count':len(hashes)},indent=2));return
    root=Path.home()/'.local/share/zanycade/overlay-backups';root.mkdir(parents=True,exist_ok=True)
    backup=Path(tempfile.mkdtemp(prefix=targets['release']+'-',dir=str(root)))
    receipt={'destination':str(destination),'backup':str(backup),'assets':hashes,'targets':[],'runtime_test':'pending'}
    for i,(path,old,new,existed,mode) in enumerate(planned):
        (backup/str(i)).write_bytes(old)
        receipt['targets'].append({'path':str(path),'existed':existed,'mode':mode,'before_sha256':digest(old),'after_sha256':digest(new)})
    (backup/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    destination.mkdir(parents=True)
    for name in hashes:shutil.copyfile(str(release/name),str(destination/name))
    written=[]
    try:
        for path,old,new,existed,mode in planned:
            if path.exists()!=existed or (path.read_bytes() if existed else b'')!=old:raise ValueError('Concurrent override change: '+str(path))
            atomic(path,new,mode);written.append((path,old,new,existed,mode))
        for path,old,new,existed,mode in planned:
            if path.read_bytes()!=new:raise ValueError('Override readback failed')
        for name,sha in hashes.items():
            if digest((destination/name).read_bytes())!=sha:raise ValueError('Installed asset readback failed')
    except Exception:
        for path,old,new,existed,mode in reversed(written):
            if path.read_bytes()==new:
                if existed:atomic(path,old,mode)
                else:path.unlink()
        raise
    print(json.dumps(receipt,indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('release',type=Path,nargs='?');mode=p.add_mutually_exclusive_group();mode.add_argument('--apply',action='store_true');mode.add_argument('--restore',type=Path);a=p.parse_args()
    if a.restore:restore(a.restore)
    elif a.release:install(a.release,a.apply)
    else:p.error('Supply a release directory or --restore BACKUP_DIRECTORY')
