#!/usr/bin/env python3
"""Build documentation/configuration data only; no network, emulator or hardware access."""
import csv
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def build(games, settings, reference, overrides):
    if overrides.get('schema_version') != 1:
        raise ValueError('Unsupported overrides schema')
    known = {g['path'] for g in games}
    if len(known) != len(games):
        raise ValueError('Duplicate inventory paths')
    if set(overrides['games']) - known:
        raise ValueError('Override refers to a missing inventory path')
    rows = []
    allowed = {'actions', 'bindings', 'led_channels', 'verification', 'evidence', 'notes'}
    for game in games:
        path = game['path']
        ref = reference.get(Path(path).stem) if game['system'] in ('arcade', 'neogeo') else None
        inputs = ref['input'] if ref else {}
        row = {
            'id': path, 'system': game['system'], 'title': game['title'],
            **settings.get(path, {'configured_emulator': None, 'selection_source': 'unknown'}),
            'inventory_players': game.get('players') or None,
            'reference_rom': Path(path).stem if ref else None,
            'reference_players': int(inputs['players']) if inputs.get('players') else None,
            'reference_button_count': int(inputs['buttons']) if inputs.get('buttons') else None,
            'reference_control_type': inputs.get('control'),
            'reference_clone_of': ref.get('clone_of') if ref else None,
            'reference_runnable': ref.get('runnable') if ref else None,
            'reference_actions': ref['action_labels'] if ref else {},
            'reference_label_function': ref['label_function'] if ref else None,
            'actions': {}, 'bindings': [], 'led_channels': None,
            'verification': 'unverified', 'evidence': [], 'notes': '',
        }
        override = overrides['games'].get(path, {})
        if set(override) - allowed:
            raise ValueError('Unknown override field for ' + path)
        row.update(override)
        if row['verification'] not in ('unverified', 'input_reviewed', 'source_reviewed', 'cabinet_tested'):
            raise ValueError('Invalid verification for ' + path)
        if not isinstance(row['actions'], dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in row['actions'].items()):
            raise ValueError('Actions must map control IDs to descriptions')
        if not isinstance(row['bindings'], list) or not isinstance(row['evidence'], list) or not isinstance(row['notes'], str):
            raise ValueError('Invalid override types')
        for b in row['bindings']:
            if set(b) != {'player', 'action', 'panel_button', 'evidence'} or type(b['player']) is not int or not 1 <= b['player'] <= 4 or b['action'] not in row['actions'] or b['panel_button'] not in ('A','B','X','Y','L','R','RT','Start','Select') or not b['evidence']:
                raise ValueError('Invalid physical binding for ' + path)
        channels = row['led_channels']
        if channels is not None:
            if not isinstance(channels, list) or any(type(n) is not int or not 0 <= n < 16 for n in channels) or len(set(channels)) != len(channels):
                raise ValueError('Invalid LED channels for ' + path)
            if row['verification'] != 'cabinet_tested' or not row['evidence']:
                raise ValueError('LED mappings require cabinet evidence')
        if row['verification'] != 'unverified' and not row['evidence']:
            raise ValueError('Verified records require evidence')
        rows.append(row)
    return rows


def main():
    folder = ROOT / 'controls'
    read = lambda p: json.loads(p.read_text())
    rows = build(read(ROOT/'inventory/games.json')['games'], read(folder/'installed-settings.json')['games'],
                 read(folder/'arcade-reference.json')['games'], read(folder/'game-controls.overrides.json'))
    stats = {'inventory_entries': len(rows), 'reference_input_records': sum(r['reference_control_type'] is not None for r in rows),
             'reference_action_records': sum(bool(r['reference_actions']) for r in rows),
             'configured_emulators': sum(r['configured_emulator'] is not None for r in rows),
             'source_reviewed': sum(r['verification'] == 'source_reviewed' for r in rows),
             'input_reviewed': sum(r['verification'] == 'input_reviewed' for r in rows),
             'cabinet_tested': sum(r['verification'] == 'cabinet_tested' for r in rows)}
    (folder/'game-controls.json').write_text(json.dumps({'schema_version': 1, 'date': '2026-12-13', 'summary': stats, 'games': rows}, indent=2)+'\n')
    fields = ['id','title','system','configured_emulator','selection_source','reference_players','reference_button_count','reference_control_type','reference_actions','verification','led_channels']
    with (folder/'game-controls.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction='ignore', lineterminator='\n'); writer.writeheader()
        for row in rows:
            writer.writerow({**row, 'reference_actions': '; '.join(k+': '+v for k,v in row['reference_actions'].items()), 'led_channels': 'unknown' if row['led_channels'] is None else json.dumps(row['led_channels'])})
    body = []
    for r in rows:
        actions = '; '.join(k+': '+v for k,v in r['reference_actions'].items()) or 'Unknown'
        cells = [r['title'],r['id'],r['configured_emulator'] or 'Unknown',r['reference_players'],r['reference_button_count'],r['reference_control_type'] or 'Unknown',actions,r['verification']]
        body.append('<tr>'+''.join('<td>'+html.escape(str(v) if v is not None else 'Unknown')+'</td>' for v in cells)+'</tr>')
    page = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Zanycade game controls</title><style>body{font:16px system-ui;margin:2rem;color:#e7edf7;background:#111827}a{color:#93c5fd}input{padding:.7rem;width:min(90%,600px)}table{border-collapse:collapse;width:100%;margin-top:1rem}td,th{padding:.65rem;text-align:left;border-bottom:1px solid #374151}th{background:#1f2937;position:sticky;top:0}td:nth-child(2){font-family:monospace}tr[hidden]{display:none}.scroll{overflow:auto}</style><h1>Game controls</h1><p>Historical arcade reference and configured emulator selections, captured December 13, 2026. Button numbers are original game inputs, not cabinet button labels or LED channels. Player count can include alternating players. All physical mappings remain unverified.</p><p><a href="README.md">Configuration guide</a> · <a href="game-controls.json">JSON</a> · <a href="game-controls.csv">CSV</a></p><label for="search">Search title, ROM, emulator, control type or action</label><br><input id="search" type="search" placeholder="Examples: Simpsons, trackball, Fire"><p id="count"></p><div class="scroll"><table><thead><tr><th>Game</th><th>ROM path</th><th>Configured emulator</th><th>Reference players</th><th>Reference buttons</th><th>Control type</th><th>Reference actions</th><th>Physical verification</th></tr></thead><tbody>'''+''.join(body)+'''</tbody></table></div><script>const rows=[...document.querySelectorAll('tbody tr')];const search=document.querySelector('#search');function filter(){let n=0;const q=search.value.toLowerCase();for(const row of rows){row.hidden=!row.textContent.toLowerCase().includes(q);if(!row.hidden)n++;}document.querySelector('#count').textContent=n+' of '+rows.length+' inventory entries';}search.addEventListener('input',filter);filter();</script></html>'''
    (folder/'index.html').write_text(page)
    print(json.dumps(stats, indent=2))


if __name__ == '__main__':
    main()
