import contextlib
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('controller', str(ROOT / 'setLedByGame.py'))
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)


class Channel:
    duty_cycle = 999


class PCA:
    def __init__(self):
        self.channels = [Channel() for _ in range(16)]


class Tests(unittest.TestCase):
    WIRING = {'schema_version': 1, 'boards': [64], 'lamps': {'P1-A': 0, 'P2-A': 8, 'P3-A': None, 'Trackball': None}}

    def run_main(self, wiring, games, rom):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / 'config.json').write_text(json.dumps({'schema_version': 1, 'assignments': {'arcade': [5]}}))
            (d / 'wiring.json').write_text(json.dumps(wiring))
            (d / 'games.json').write_text(json.dumps({'schema_version': 1, 'games': games}))
            out = io.StringIO()
            with patch.object(c, 'hardware', side_effect=AssertionError('hardware opened')), contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
                code = c.main(['arcade', 'core', rom, '--config', str(d / 'config.json'), '--wiring', str(d / 'wiring.json'), '--games', str(d / 'games.json'), '--dry-run'])
            return code, json.loads(out.getvalue()) if code == 0 else None

    def test_game_lamps_take_priority_and_report_unwired(self):
        games = {'/rom/a.zip': ['P1-A', 'P2-A', 'P3-A', 'Trackball'], '/rom/none.zip': []}
        code, plan = self.run_main(self.WIRING, games, '/rom/a.zip')
        self.assertEqual((code, plan['channels'], plan['not_wired']), (0, [0, 8], ['P3-A', 'Trackball']))
        self.assertEqual(self.run_main(self.WIRING, games, '/rom/none.zip')[1]['channels'], [])
        self.assertEqual(self.run_main(self.WIRING, games, '/rom/other.zip')[1]['channels'], [5])

    def test_new_board_only_needs_wiring(self):
        wiring = {'schema_version': 1, 'boards': [64, 65], 'lamps': {'P1-A': 0, 'P2-A': 8, 'P3-A': 16, 'Trackball': 31}}
        self.assertEqual(self.run_main(wiring, {'/rom/a.zip': ['P1-A', 'P3-A', 'Trackball']}, '/rom/a.zip')[1]['channels'], [0, 16, 31])
        both = c.Boards([PCA(), PCA()])
        self.assertEqual(c.apply(both, [0, 16, 31], sleep=lambda _: None), [65535 if i in (0, 16, 31) else 0 for i in range(32)])

    def test_invalid_wiring(self):
        for change in [{'boards': []}, {'boards': [64, 64]}, {'boards': [3]}, {'lamps': {'P1-A': 16}}, {'lamps': {'P1-A': 1, 'P1-B': 1}}, {'lamps': {'P1-A': True}}]:
            self.assertEqual(self.run_main({**self.WIRING, **change}, {}, 'x')[0], 1)
        self.assertEqual(self.run_main(self.WIRING, {'x': ['P9-Z']}, 'x')[0], 1)

    def test_selection_priority_and_explicit_empty(self):
        data = {'rom path': [], 'system': [2], 'emulator': [3]}
        self.assertEqual(c.select(data, 'system', 'emulator', 'rom path')['channels'], [])
        self.assertEqual(c.select(data, 'system', 'emulator', 'unknown')['channels'], [2])
        self.assertEqual(c.select(data, 'unknown', 'emulator', '')['channels'], [3])
        self.assertEqual(c.select(data, 'unknown', '', '')['channels'], list(range(16)))

    def test_all_effects_end_exactly(self):
        for effect in ['none', 'breathe', 'wave', 'startup']:
            for selected in [[], [1, 3, 9, 11], list(range(16))]:
                actual = c.apply(PCA(), selected, effect, sleep=lambda _: None)
                self.assertEqual(actual, [65535 if i in selected else 0 for i in range(16)])
        self.assertEqual(c.fade_values(True)[-1], 65535)
        self.assertEqual(c.fade_values(False)[-1], 0)

    def test_invalid_channels(self):
        for value in [[-1], [16], [True], [1.2], [1, 1], '1', None]:
            with self.assertRaises(ValueError):
                c.channels(value)

    def test_dry_run_rom_spaces_and_no_hardware(self):
        with tempfile.TemporaryDirectory() as d:
            config = Path(d) / 'config.json'
            config.write_text(json.dumps({'schema_version': 1, 'assignments': {'/rom/My Game.zip': [5]}}))
            out = io.StringIO()
            with patch.object(c, 'hardware', side_effect=AssertionError('hardware opened')), contextlib.redirect_stdout(out):
                self.assertEqual(c.main(['arcade', 'mame', '/rom/My Game.zip', '--config', str(config), '--dry-run']), 0)
            self.assertEqual(json.loads(out.getvalue())['channels'], [5])

    def test_invalid_config_fails_before_hardware(self):
        with tempfile.TemporaryDirectory() as d:
            config = Path(d) / 'config.json'
            config.write_text('{bad')
            with patch.object(c, 'hardware', side_effect=AssertionError('hardware opened')), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(c.main(['--config', str(config)]), 1)

    def test_writer_exclusion_and_release(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'lock'
            with c.writer_lock(path):
                with self.assertRaises(TimeoutError):
                    with c.writer_lock(path, timeout=0.01):
                        self.fail('Second writer entered')
            with c.writer_lock(path):
                pass

    def test_readback_error_not_reported_as_success(self):
        class Broken:
            @property
            def duty_cycle(self):
                return 7
            @duty_cycle.setter
            def duty_cycle(self, value):
                pass
        pca = PCA()
        pca.channels[0] = Broken()
        with self.assertRaises(RuntimeError):
            c.apply(pca, [], sleep=lambda _: None)

    def test_hardware_error_returns_failure(self):
        with tempfile.TemporaryDirectory() as d:
            with patch.object(c, 'writer_lock', return_value=contextlib.nullcontext()), patch.object(c, 'hardware', side_effect=OSError('I2C unavailable')), patch.object(c, 'RotatingFileHandler', return_value=c.logging.NullHandler()), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(c.main([]), 1)

    def test_hardware_free_import(self):
        subprocess.run([sys.executable, '-c', "import runpy,sys; runpy.run_path(sys.argv[1],run_name='inspection'); assert 'board' not in sys.modules and 'adafruit_pca9685' not in sys.modules", str(ROOT / 'setLedByGame.py')], check=True)

    def test_live_mappings_preserved(self):
        current = c.load_assignments(ROOT / 'led-assignments.json')
        original = json.loads((ROOT.parent / 'game-channel-assignments.json').read_text())['assignments']
        self.assertEqual(current, original)


if __name__ == '__main__':
    unittest.main()
