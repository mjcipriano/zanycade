import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('batch', ROOT/'tools/build_overlay_batch.py')
batch = importlib.util.module_from_spec(spec)
spec.loader.exec_module(batch)

class BatchTests(unittest.TestCase):
    def test_paths_with_spaces_and_order(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            job = root/'job.json'
            job.write_text(json.dumps(dict(release='v-test', originals='original art', output='new build', placements='placements.json', targets='targets.json', chromium='/bin/chromium')))
            output, steps = batch.commands(job)
            self.assertEqual(output, str(root/'new build'))
            self.assertEqual([name for name, _ in steps], ['catalog','build','render','compress','validate','package'])
            self.assertIn(str(root/'original art'), steps[1][1])
            self.assertEqual(steps[-1][1][-1], str(root/'targets.json'))
            self.assertFalse((root/'new build').exists())
