#!/usr/bin/env python3
"""List every lamp a game can use, for all four players, from the reviewed control catalogue.

Lamp names do not depend on wiring: lighting/controller/lamp-channels.json says which are connected.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROMS = '/home/pi/RetroPie/roms/'
OUTER = {'A', 'B', 'X', 'Y'}
# Installed after the inventory of December 13, 2026: players and buttons, read from the game's source.
ADDED = {
    'love/battle-at-zany-gate.love': (4, ('A', 'B', 'X', 'Y', 'Start', 'Select')),
    'love/zany-party.love': (4, ('A', 'B', 'X', 'Y', 'Start', 'Select')),
    # these two move the lamps themselves while they run; this is what lights until they have started
    'love/zany-sing.love': (4, ('A', 'B', 'X', 'Y', 'Start', 'Select'), ('P1-L', 'P1-R', 'P2-L', 'P2-R', 'Trackball')),
    'love/zany-jukebox.love': (4, ('A', 'B', 'X', 'Y', 'Start', 'Select'), ('P1-L', 'P1-R', 'P2-L', 'P2-R', 'Trackball')),
    'godot-engine/DotsAdventure-v0.4.zip': (4, ('A', 'B', 'Start', 'Select')),
}
UTILITY = ['Utility-Exit', 'Utility-Reset', 'Utility-Hotkey', 'Utility-Pause']


def trackball_games():
    """Ids whose guide says the ball works; a later release replaces an earlier one."""
    ball = {}
    files = sorted((ROOT/'overlays').glob('placements*.json'), key=lambda p: int((re.findall(r'v(\d+)', p.name) or ['1'])[0]))
    for f in files:
        ev = ROOT/'overlays'/f.name.replace('placements', 'evidence')
        games = json.loads(ev.read_text())['games'] if ev.exists() else {}
        for g in json.loads(f.read_text())['games']:
            same = games.get(g['slug'], {}).get('also', []) if isinstance(games, dict) else []
            for i in [g['id'], *same]:
                ball[i] = bool(re.search(r'ball', g.get('sidebar_note') or '', re.I))
    return ball


def lamps(game, ball, shared_start):
    used = {'P1-Select'}
    for b in game['bindings']:
        p, k = 'P%d' % b['player'], b['panel_button']
        if 'menu' in game['actions'][b['action']].lower() or (b['player'] > 2 and k not in OUTER | {'Start', 'Select'}):
            continue
        used |= {p+'-'+k, p+'-Select'}
    # Early records list only action buttons; every active player still has Start unless the notes say otherwise.
    if not any(b['panel_button'] == 'Start' for b in game['bindings']) and not re.search(r'no Start (button|input)', game['notes'], re.I):
        used |= {'P%d-Start' % b['player'] for b in game['bindings']}
    if shared_start:
        used.add('P2-Start')
    order = [p+'-'+k for p in ('P1', 'P2', 'P3', 'P4') for k in ('A', 'B', 'X', 'Y', 'L', 'R', 'RT', 'Start', 'Select')]
    return [x for x in order if x in used] + (['Trackball'] if ball else []) + UTILITY


def main():
    catalog = json.loads((ROOT/'controls/game-controls.json').read_text())['games']
    known = set(json.loads((ROOT/'lighting/controller/lamp-channels.json').read_text())['lamps'])
    ball = trackball_games()
    out = {}
    for g in catalog:
        if g['verification'] == 'unverified':
            continue
        alternating = bool(re.search(r'P2 Start (selects|chooses)', g['notes']))
        out[ROMS+g['id']] = lamps(g, ball.get(g['id']) or g['notes'].startswith('Trackball works.'), alternating)
        assert set(out[ROMS+g['id']]) <= known, g['id']
    for i, (players, buttons, *more) in ADDED.items():
        out[ROMS+i] = ['P%d-%s' % (p+1, b) for p in range(players) for b in buttons] + [x for m in more for x in m] + UTILITY
        assert set(out[ROMS+i]) <= known, i
    body = ',\n'.join('  %s: %s' % (json.dumps(k), json.dumps(v, separators=(',', ':'))) for k, v in sorted(out.items()))
    (ROOT/'lighting/controller/game-lamps.json').write_text('{"schema_version": 1, "games": {\n'+body+'\n}}\n')
    print(len(out), 'games,', sum('Trackball' in v for v in out.values()), 'use the trackball,', sum(any(x.startswith('P3') for x in v) for v in out.values()), 'use P3')


if __name__ == '__main__':
    main()
