#!/usr/bin/env python3
"""Add reviewed deployment targets and artifact hashes to a new rendered build."""
import argparse
import hashlib
import json
from pathlib import Path

def package(build,targets_file):
    targets=json.loads(targets_file.read_text());manifest=json.loads((build/'manifest.json').read_text())
    if (build/'targets.json').exists() or (build/'asset-hashes.json').exists():raise ValueError('Package already exists; use a new build')
    if targets['release']!=manifest['release']:raise ValueError('Release names differ')
    games={g['slug']:g for g in manifest['games']}
    if {g['slug'] for g in targets['games']}!=set(games):raise ValueError('Targets must match built games')
    assets={}
    for t in targets['games']:
        if len(t['core_sha256'])!=64 or any(c not in '0123456789abcdef' for c in t['core_sha256']):raise ValueError('Invalid core hash')
        t['original_sha256']=games[t['slug']]['original_sha256']
        for suffix in ['.cfg','-play.png','-help.png']:
            name=t['slug']+suffix;assets[name]=hashlib.sha256((build/name).read_bytes()).hexdigest()
    (build/'targets.json').write_text(json.dumps(targets,indent=2)+'\n')
    (build/'asset-hashes.json').write_text(json.dumps(assets,indent=2)+'\n')
    (build/'SHA256SUMS').write_text(''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.name+'\n' for f in sorted(build.iterdir()) if f.suffix in ['.cfg','.png','.svg']))
    print('Packaged {} games / {} deployment assets'.format(len(games),len(assets)))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('build',type=Path);p.add_argument('targets',type=Path);a=p.parse_args();package(a.build,a.targets)
