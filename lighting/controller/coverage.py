#!/usr/bin/env python3
"""Report static ROM/system coverage without importing hardware or running games."""
import csv
import json
from pathlib import Path
import sys
from setLedByGame import load_assignments, select


def main():
    root = Path(__file__).resolve().parents[2]
    assignments = load_assignments(Path(__file__).with_name('led-assignments.json'))
    games = json.loads((root / 'inventory/games.json').read_text())['games']
    out = csv.writer(sys.stdout)
    out.writerow(['system', 'title', 'rom_path', 'match_without_emulator', 'configured_channels', 'physical_mapping'])
    for game in games:
        path = '/home/pi/RetroPie/roms/' + game['path']
        plan = select(assignments, game['system'], '', path)
        out.writerow([game['system'], game['title'], game['path'], plan['match'],
                      ' '.join(str(x) for x in plan['channels']), 'unverified'])


if __name__ == '__main__':
    main()
