#!/usr/bin/env python3
"""Bounded read-only cabinet queries. No deployment, input or lighting operations."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

STATUS = r"""
import json, subprocess
checks = {
 'hostname': ['hostname'], 'kernel': ['uname','-srmo'],
 'memory': ['free','-m'], 'storage': ['df','-h','/'],
 'display': ['tvservice','-s'], 'temperature': ['vcgencmd','measure_temp'],
 'throttled': ['vcgencmd','get_throttled'],
 'processes': ['ps','-eo','pid,ppid,comm'],
}
out={}
for key, command in checks.items():
 try:
  r=subprocess.run(command,stdout=subprocess.PIPE,stderr=subprocess.PIPE,universal_newlines=True,timeout=3)
  out[key]={'exit':r.returncode,'stdout':r.stdout,'stderr':r.stderr}
 except Exception as e: out[key]={'error':str(e)}
print(json.dumps({'schema_version':1,'operation':'status','data':out}))
"""
GAMES = r"""
import glob, os, json
rows=[]
for pattern in ['/home/pi/RetroPie/roms/godot-engine/*.zip','/home/pi/RetroPie/roms/godot-engine/*.pck','/home/pi/RetroPie/roms/love/*.love']:
 for p in sorted(glob.glob(pattern)):
  s=os.stat(p);rows.append({'path':p,'bytes':s.st_size,'mtime':s.st_mtime})
print(json.dumps({'schema_version':1,'operation':'games','games':rows}))
"""

def main():
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--ssh-target',required=True,help='Existing user@host or SSH alias')
 parser.add_argument('--known-hosts',type=Path,help='Optional existing trusted host record')
 parser.add_argument('operation',choices=['status','games','screenshot'])
 parser.add_argument('--output',type=Path,help='New local PNG path for screenshot; never overwritten')
 a=parser.parse_args()
 if not re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9_.@:-]*',a.ssh_target):parser.error('Invalid SSH target')
 if a.operation=='screenshot' and (not a.output or a.output.exists()):parser.error('Screenshot requires a new output path')
 cmd=['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=8']
 if a.known_hosts:
  if not a.known_hosts.is_file():parser.error('Known-hosts file does not exist')
  cmd+=['-o','UserKnownHostsFile='+str(a.known_hosts.resolve())]
 cmd += [a.ssh_target,'timeout 25s python3 -']
 code=STATUS if a.operation=='status' else GAMES
 if a.operation=='screenshot':code=Path(__file__).with_name('snapshot_legacy.py').read_text()
 try:r=subprocess.run(cmd,input=code.encode(),capture_output=True,timeout=35)
 except subprocess.TimeoutExpired:
  print(json.dumps({'error':'SSH operation timed out'}),file=sys.stderr);return 1
 if r.returncode:
  print(r.stderr.decode(errors='replace'),file=sys.stderr);return r.returncode
 if a.operation=='screenshot':
  if not r.stdout.startswith(b'\x89PNG\r\n\x1a\n'):raise RuntimeError('Invalid PNG response')
  with a.output.open('xb') as out:out.write(r.stdout)
  print(json.dumps({'schema_version':1,'operation':'screenshot','path':str(a.output),'bytes':len(r.stdout),'source':'legacy-dispmanx','width':640,'height':360}))
 else:
  result=json.loads(r.stdout);print(json.dumps(result,indent=2))
 return 0

if __name__=='__main__':sys.exit(main())
