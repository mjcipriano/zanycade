#!/usr/bin/env python3
"""Check that games really start on the cabinet, without using its screen, sound, controls or saved settings.

Each game is loaded in the cabinet's own emulator core, run for a few seconds and given a virtual coin and
Start. Results are one JSON line per game; --sheet draws a picture before and after pressing Start.

  tools/test_game_start.py arcade/pacman.zip arcade/starwars.zip --out results.jsonl --sheet results.png \\
      -- pi@zanycade.local

Everything after -- goes to ssh. The core comes from the control catalogue unless given as CORE:GAME.
--bios FILE tests a BIOS fix first: a JSON object {"stvbios": {"file in zip": "path under RetroPie/BIOS"}}.
The archives are built in a temporary folder on the cabinet and removed afterwards.
"""
import argparse, base64, json, subprocess, sys, zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent


def picture(shot):
    from PIL import Image, ImageFilter
    width, height, pixel_format, data = shot
    raw = {0: 'BGR;15', 1: 'BGRX', 2: 'BGR;16'}[pixel_format]
    image = Image.frombytes('RGB', (width, height), zlib.decompress(base64.b64decode(data)), 'raw', raw)
    shrink = max(1, max(image.size)//320)
    if shrink > 2:  # keep thin vector lines visible
        image = image.filter(ImageFilter.MaxFilter(shrink | 1))
    image.thumbnail((160, 170))
    return image


def sheet(rows, path):
    from PIL import Image, ImageDraw
    rows = [r for r in rows if r.get('snap')]
    out = Image.new('RGB', (330*5, 190*max(1, -(-len(rows)//5))), (40, 40, 40))
    for i, row in enumerate(rows):
        x, y = i % 5*330, i//5*190
        ImageDraw.Draw(out).text((x+3, y+1), Path(row['rom']).stem+' '+row['core'][3:], fill='white')
        for j, name in enumerate(('attract', 'end')):
            if name in row['snap']:
                out.paste(picture(row['snap'][name]), (x+2+j*163, y+16))
    out.save(path)


def main():
    argv = sys.argv[1:]
    ssh = argv[argv.index('--')+1:] if '--' in argv else []
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('games', nargs='+', help='system/file.zip, optionally CORE:system/file.zip')
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--sheet', type=Path)
    p.add_argument('--bios', type=Path)
    p.add_argument('--frames', type=int, default=1500)
    p.add_argument('--seconds', type=int, default=22, help='stop each game after this long')
    p.add_argument('--parallel', type=int, default=3)
    a = p.parse_args(argv[:argv.index('--')] if '--' in argv else argv)
    if not ssh:
        p.error('give the ssh destination after --')
    catalog = {g['id']: g['configured_emulator'] for g in json.loads((HERE.parent/'controls/game-controls.json').read_text())['games']}
    jobs = []
    for game in a.games:
        core, _, name = game.rpartition(':')
        jobs.append([core or catalog[name], name, []])
    config = {'jobs': jobs, 'frames': a.frames, 'seconds': a.seconds, 'parallel': a.parallel,
              'bios': json.loads(a.bios.read_text()) if a.bios else {}}
    code = (HERE/'game_start_remote.py').read_text().replace('__CONFIG__', repr(json.dumps(config)))
    with a.out.open('wb') as f:
        subprocess.run(['ssh', *ssh, 'setarch linux32 -X python3 -u -'], input=code.encode(), stdout=f, check=True)
    rows = [json.loads(line) for line in a.out.read_text().splitlines()]
    for r in rows:
        state = r.get('stopped') or ('started' if r.get('load') else 'did not start')
        print(f"{state:14} {Path(r.get('rom', '')).name:24} {r.get('core', '')} {r.get('frames') or 0} frames", *[b for b in r.get('bad', []) if 'NOT FOUND' in b.upper()][:4] if not r.get('load') else '')
    if a.sheet:
        sheet(rows, a.sheet)


if __name__ == '__main__':
    main()
