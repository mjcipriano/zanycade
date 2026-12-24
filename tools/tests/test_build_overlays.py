import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('overlays', ROOT/'tools/build_overlays.py')
overlays = importlib.util.module_from_spec(spec)
spec.loader.exec_module(overlays)

class CompactSidebarTests(unittest.TestCase):
    def setUp(self):
        self.colors = overlays.load_sources()[1]

    def test_only_used_buttons_are_listed(self):
        out = overlays.compact_sidebar(112, 230, 0.62, self.colors, {'P1': {'A': 'Face Left', 'B': 'Face Right'}}, 'Ball: Swing')
        for word in ('Face', 'Left', 'Right', 'Ball: Swing', 'HOTKEY + RT'):
            self.assertIn('>'+word+'<', out)
        self.assertNotIn('Unused', out)

    def test_refuses_unreviewed_or_cramped_layouts(self):
        with self.assertRaises(ValueError):
            overlays.compact_sidebar(112, 230, 0.62, self.colors, None)
        with self.assertRaises(ValueError):
            overlays.compact_sidebar(112, 150, 0.62, self.colors, {'P1': {'A': 'Left', 'B': 'Right'}})

if __name__ == '__main__':
    unittest.main()
