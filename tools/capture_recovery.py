#!/usr/bin/env python3
"""Read-only SSH recovery capture to a private local directory; never restores or runs hooks."""
import argparse
import gzip
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import tarfile
import time
from pathlib import Path
GROUPS = {'configuration': ['/opt/retropie/configs',
                   '/etc/emulationstation/es_systems.cfg',
                   '/etc/emulationstation/es_systems.cfg.bak',
                   '/etc/emulationstation/es_systems.cfg_McAirpos.bak',
                   '/home/pi/custom',
                   '/home/pi/scripts',
                   '/home/pi/.emulationstation',
                   '/home/pi/.config',
                   '/home/pi/.bashrc',
                   '/home/pi/.profile',
                   '/home/pi/.asoundrc',
                   '/home/pi/.local/share',
                   '/home/pi/notes.txt',
                   '/home/pi/RetroPie/scripts',
                   '/home/pi/RetroPie/retropiemenu',
                   '/home/pi/RetroPie-BGM-Player',
                   '/home/pi/RetroPie-Setup',
                   '/home/pi/RetroPie-Godot-Game-Engine-Emulator',
                   '/home/pi/RetroPie-Itchio-Godot-Scraper',
                   '/home/pi/RetroPie-Convert-Videos',
                   '/home/pi/McAirpos',
                   '/home/pi/retromoonlight',
                   '/home/pi/moonlight-embedded'],
 'makecode-games': ['/home/pi/RetroPie/roms/makecode'],
 'owner-theme-additions': ['/etc/emulationstation/themes/hurstyblue/coralyn',
                           '/etc/emulationstation/themes/hurstyblue/michael',
                           '/etc/emulationstation/themes/hurstyblue/rose',
                           '/etc/emulationstation/themes/hurstyblue/violet',
                           '/etc/emulationstation/themes/hurstyblue/zanybots',
                           '/etc/emulationstation/themes/hurstyblue/godot-engine',
                           '/etc/emulationstation/themes/hurstyblue/makecode',
                           '/etc/emulationstation/themes/hurstyblue/moonlight',
                           '/etc/emulationstation/themes/carbon/godot-engine',
                           '/etc/emulationstation/themes/carbon/makecode',
                           '/etc/emulationstation/themes/carbon/moonlight',
                           '/home/pi/custom/themes'],
 'rom-support': ['/home/pi/RetroPie/roms'],
 'bios': ['/home/pi/RetroPie/BIOS'],
 'themes': ['/etc/emulationstation/themes'],
 'overlays': ['/opt/retropie/configs/all/retroarch/overlay'],
 'runtimes': ['/opt/retropie/emulators',
              '/opt/retropie/libretrocores',
              '/opt/retropie/ports',
              '/opt/retropie/supplementary',
              '/opt/retropie/lib',
              '/opt/retropie/VERSION',
              '/usr/local',
              '/boot',
              '/lib/modules',
              '/etc/systemd/system',
              '/etc/udev/rules.d',
              '/etc/modprobe.d',
              '/etc/modules',
              '/etc/rc.local',
              '/etc/fstab',
              '/etc/asound.conf',
              '/etc/samba/smb.conf',
              '/etc/dhcpcd.conf',
              '/etc/hostname'],
 'custom-games': ['/home/pi/RetroPie/roms/godot-engine',
                  '/home/pi/RetroPie/roms/love',
                  '/home/pi/DotsAdventure.pck'],
 'presentation': ['/home/pi/RetroPie/splashscreens', '/home/pi/RetroPie/roms/music']}
EXCLUDES = ['*/.ssh', '*/.gnupg', '*/wpa_supplicant.conf', '*.db', '*.db-*', '*.sqlite', '*.sqlite-*', '*.sqlite3', '*.sqlite3-*', '*/.git']

def digest(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda: f.read(8 * 1024 * 1024), b''):
            h.update(b)
    return h.hexdigest()

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--sudo-read', action='store_true', help='Use noninteractive sudo only for tar reads')
    ap.add_argument('--ssh-target', required=True)
    ap.add_argument('--known-hosts', required=True, type=Path)
    ap.add_argument('--destination', required=True, type=Path)
    ap.add_argument('--groups', nargs='+', choices=GROUPS, default=list(GROUPS))
    a = ap.parse_args()
    if not re.fullmatch('[A-Za-z0-9_][A-Za-z0-9_.@:-]*', a.ssh_target):
        ap.error('Invalid SSH target')
    a.destination.mkdir(parents=True, exist_ok=True, mode=0o700)
    os.chmod(a.destination, 0o700)
    ssh = ['ssh', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'ConnectTimeout=10', '-o', 'UserKnownHostsFile=' + str(a.known_hosts.resolve()), a.ssh_target]
    for group in a.groups:
        final = a.destination / (group + '.tar.gz')
        part = final.with_suffix(final.suffix + '.partial')
        receipt = a.destination / (group + '.receipt.json')
        if final.exists() or part.exists() or receipt.exists():
            raise SystemExit('Refusing overwrite: ' + str(final))
        roots = GROUPS[group]
        code = 'import os,json; print(json.dumps([p for p in ' + repr(roots) + ' if os.path.lexists(p)]))'
        available = json.loads(subprocess.check_output(ssh + ['python3 -c ' + shlex.quote(code)]))
        missing = sorted(set(roots) - set(available))
        excludes = list(EXCLUDES)
        if group == 'configuration':
            excludes += ['opt/retropie/configs/all/retroarch/overlay', 'home/pi/custom/roms-fullsets/roms', '*/.cache']
        argv = (['sudo', '-n'] if a.sudo_read else []) + ['tar', '-C', '/', '--numeric-owner', '--acls', '--xattrs']
        for e in excludes:
            argv += ['--exclude=' + e]
        argv += ['-cf', '-', '--'] + [p.lstrip('/') for p in available]
        command = shlex.join(argv)
        if group == 'rom-support':
            selector = "import os,sys; from pathlib import Path; root=Path('/home/pi/RetroPie/roms'); exts={'.xml','.cfg','.srm','.sav','.png','.jpg','.jpeg','.mp4','.sh','.nv','.hi','.rtc'}; [(sys.stdout.buffer.write(os.fsencode(str(p).lstrip('/'))+b'\\0')) for d,ds,fs in os.walk(root) for n in fs for p in [Path(d)/n] if p.suffix.lower() in exts or '.state' in n]"
            args = argv[:argv.index('-cf')] + ['--null', '--verbatim-files-from', '--no-recursion', '-cf', '-', '-T', '-']
            command = 'set -o pipefail; python3 -c ' + shlex.quote(selector) + ' | ' + shlex.join(args)
        print('Capturing ' + group, flush=True)
        started = time.time()
        with part.open('xb') as out, (a.destination / (group + '.stderr')).open('xb') as err:
            proc = subprocess.Popen(ssh + [command], stdout=subprocess.PIPE, stderr=err)
            # Compress on the backup host to reduce load on the Raspberry Pi.
            with gzip.GzipFile(filename='', mode='wb', compresslevel=1, fileobj=out, mtime=0) as compressed:
                shutil.copyfileobj(proc.stdout, compressed, length=1024 * 1024)
            proc.stdout.close()
            proc.wait()
        if proc.returncode:
            raise SystemExit('Capture failed for ' + group + '; partial and private stderr retained')
        manifest = a.destination / (group + '.manifest.jsonl')
        count = 0
        total = 0
        with tarfile.open(part, 'r|gz') as tf, manifest.open('x') as out:
            for m in tf:
                row = {'path': m.name, 'size': m.size, 'mode': m.mode, 'uid': m.uid, 'gid': m.gid, 'mtime': m.mtime, 'type': m.type.decode('ascii', 'replace'), 'linkname': m.linkname}
                if m.isfile():
                    h = hashlib.sha256()
                    f = tf.extractfile(m)
                    for chunk in iter(lambda: f.read(1024 * 1024), b''):
                        h.update(chunk)
                    row['sha256'] = h.hexdigest()
                    total += m.size
                out.write(json.dumps(row) + '\n')
                count += 1
        sha = digest(part)
        part.rename(final)
        receipt.write_text(json.dumps({'group': group, 'archive': final.name, 'sha256': sha, 'bytes': final.stat().st_size, 'members': count, 'regular_file_bytes': total, 'roots': available, 'missing_roots': missing, 'exclusions': excludes, 'selection': 'ROM support extensions documented in RESTORE.md' if group == 'rom-support' else 'recursive roots', 'compression': 'gzip level 1 on backup host', 'started_unix': started, 'finished_unix': time.time(), 'validation': 'All archive members streamed; every regular-file payload hashed. Live multi-file consistency and boot restore untested.'}, indent=2) + '\n')
        print(group + ' verified: ' + str(count) + ' members, ' + str(final.stat().st_size) + ' compressed bytes', flush=True)
if __name__ == '__main__':
    main()
