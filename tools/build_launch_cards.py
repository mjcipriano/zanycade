#!/usr/bin/env python3
"""Draw one control card per game that runs outside RetroArch.

RetroPie's runcommand shows roms/SYSTEM/images/ROM-launching.jpg while such a game loads.
Input: JSON {game id: {title, actions {panel button: label}, stick, note, start, players, alternating}}.
"""
import argparse
import html
import json
import subprocess
import tempfile
from pathlib import Path

from build_overlays import P1_COORDS, action_circle, load_sources, svg, text


def card(game, colors):
    s = 2.55
    used = game['actions']
    out = ['<rect width="1920" height="1080" fill="#07111d"/>', '<rect x="0" y="0" width="1920" height="12" fill="#458dff"/>']
    size = min(64, round(1700/max(1, len(game['title']))/.62))
    out.append(text(960, 112, game['title'], size))
    players = game.get('players') or 1
    who = 'PLAYER 1' if players == 1 else 'ALL PLAYERS USE THE SAME BUTTONS'
    out.append(text(960, 168, who, 26, color='#9fb6cd'))
    panel = [action_circle(x, y, used.get(k) or 'Unused', colors['P1-'+k], 23 if used.get(k) else 18, 41 if used.get(k) else 31) for k, (x, y) in P1_COORDS.items()]
    out.append(f'<g transform="translate(150 60) scale({s*1.25})">{"".join(panel)}</g>')
    y = 285
    rows = [(k, used[k]) for k in ['B', 'A', 'Y', 'X', 'L', 'R', 'RT', 'Hotkey'] if used.get(k)]
    if game.get('stick'):
        a, _, b = game['stick'].partition(': ')
        rows.insert(0, (a, b) if b else ('Stick', a))
    step = min(74, 560/max(1, len(rows)))
    for k, label in rows:
        clean = label.replace('- ', '').replace('/ ', '/').replace('\u00a0', ' ')
        out.append(text(1190, y, k, 34, 'end', '#ffd34e')+text(1220, y, clean, 40, 'start'))
        y += step
    words, lines, line = (game.get('note') or '').split(), [], ''
    for w in words:
        if len(line)+len(w) > 88:
            lines.append(line)
            line = ''
        line = (line+' '+w).strip()
    lines += [line] if line else []
    for i, l in enumerate(lines[:3]):
        out.append(text(960, 905+i*40, l, 30, color='#d6e6f7'))
    if game.get('start'):
        out.append(text(960, 1040, 'START: '+game['start'], 30, color='#41dc9c'))
    return svg(''.join(out))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('games', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('chromium')
    a = p.parse_args()
    from PIL import Image
    _, colors = load_sources()
    games = json.loads(a.games.read_text())

    # render_overlays.mjs draws every NAME-sidebar.svg in one browser session, then opens index.html as a self-check.
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        names = {}
        for i, (key, game) in enumerate(games.items()):
            system, rom = key.split('/', 1)
            names[f'{i:04d}-sidebar.png'] = a.output/system/(rom.rsplit('/', 1)[-1].rsplit('.', 1)[0]+'-launching.jpg')
            (d/f'{i:04d}-sidebar.svg').write_text(card(game, colors))
        (d/'index.html').write_text('<button id="toggle" onclick="p.src=p.dataset.b">x</button><img id="preview" src="0000-sidebar.png" data-b="0000-help.png"><script>const p=document.getElementById("preview")</script>')
        # the self-check expects a second picture named like a help page
        (d/'0000-help.svg').write_text((d/'0000-sidebar.svg').read_text())
        subprocess.run(['node', str(Path(__file__).with_name('render_overlays.mjs')), str(d), a.chromium], stdout=subprocess.DEVNULL, check=True, timeout=600)
        for png, out in names.items():
            out.parent.mkdir(parents=True, exist_ok=True)
            image = Image.open(d/png).convert('RGB')
            assert image.size == (1920, 1080), image.size
            image.save(out, quality=88, optimize=True)
    print(len(names), 'cards')


if __name__ == '__main__':
    main()
