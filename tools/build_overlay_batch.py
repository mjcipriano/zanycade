#!/usr/bin/env python3
"""Build, render, compress, validate and package a reviewed overlay batch with concise output.

Reads a JSON job with release, originals, output, placements, targets and chromium.
Relative paths resolve against the job file. Does not connect to or change the cabinet.
"""
import argparse
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

def commands(job_file):
    job = json.loads(job_file.read_text())
    def path(key):
        p = Path(job[key]).expanduser()
        return str((job_file.parent / p).resolve() if not p.is_absolute() else p)
    output = path('output')
    return output, [
        ('catalog', [sys.executable, str(ROOT/'tools/build_game_controls.py')]),
        ('build', [sys.executable, str(ROOT/'tools/build_overlays.py'), '--source-dir', path('originals'), '--output-dir', output, '--release-name', job['release'], '--placements', path('placements')]),
        ('render', ['node', str(ROOT/'tools/render_overlays.mjs'), output, path('chromium')]),
        ('compress', [sys.executable, str(ROOT/'tools/compress_overlays.py'), output]),
        ('validate', [sys.executable, str(ROOT/'tools/validate_overlays.py'), output]),
        ('package', [sys.executable, str(ROOT/'tools/package_overlay_release.py'), output, path('targets')]),
    ]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('job', type=Path)
    parser.add_argument('--plan', action='store_true', help='Print commands without writing files')
    args = parser.parse_args()
    output, steps = commands(args.job.resolve())
    if args.plan:
        print(json.dumps(steps, indent=2))
        return
    if Path(output).exists() and any(Path(output).iterdir()):
        parser.error('Output must be absent or empty; released builds are immutable')
    logs = Path(output).parent / (Path(output).name + '-logs')
    logs.mkdir(exist_ok=True)
    for name, argv in steps:
        log = logs / (name + '.log')
        with log.open('w') as stream:
            result = subprocess.run(argv, cwd=ROOT, stdout=stream, stderr=subprocess.STDOUT)
        if result.returncode:
            print(f'{name}: FAILED; see {log}', file=sys.stderr)
            raise SystemExit(result.returncode)
        print(f'{name}: OK', flush=True)
    print(f'Ready for visual review: {output}/index.html')

if __name__ == '__main__':
    main()
