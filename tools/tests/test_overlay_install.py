import contextlib
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location('overlay_install',ROOT/'tools/install_overlay_release.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

class OverlayInstallTests(unittest.TestCase):
    def test_merge_preserves_unrelated_settings(self):
        old=b'# user comment\nvideo_scale = "3"\ninput_overlay = "old"\n'
        new=m.merge(old,{'input_overlay':'new','input_overlay_next_btn':'5'})
        self.assertIn(b'# user comment\nvideo_scale = "3"\n',new)
        self.assertEqual(new.count(b'input_overlay ='),1)
        self.assertIn(b'input_overlay_next_btn = "5"',new)

    def exercise(self,existed,console=False):
        with tempfile.TemporaryDirectory(prefix='overlay-test-') as d:
            tmp=Path(d);config=tmp/'config';overlays=tmp/'overlays';source=ROOT/'overlays/releases/v1';release=tmp/'release';release.mkdir()
            original=overlays/'ArcadeBezels';original.mkdir(parents=True)
            shutil.copyfile(source/'originals/sf2.png',original/'sf2.png')
            names=['sf2.cfg','sf2-play.png','sf2-help.png']
            for n in names:shutil.copyfile(source/n,release/n)
            hashes={n:hashlib.sha256((release/n).read_bytes()).hexdigest() for n in names}
            (release/'asset-hashes.json').write_text(json.dumps(hashes))
            core=tmp/'core.so';core.write_bytes(b'test core')
            targets={'release':'test','games':[{'slug':'sf2','core_name':'Test Core','core_library':str(core),'core_sha256':m.digest(core.read_bytes()),'original_sha256':m.digest((original/'sf2.png').read_bytes())}]}
            (release/'targets.json').write_text(json.dumps(targets))
            if console:
                target=targets['games'][0];target['override_name']='Tetris (World)';target['original_relative_path']='GameBezels/GB/Tetris (World).png'
                art=overlays/target['original_relative_path'];art.parent.mkdir(parents=True);shutil.copyfile(original/'sf2.png',art)
                (release/'targets.json').write_text(json.dumps(targets))
            cfg=config/'Test Core'/((targets['games'][0].get('override_name','sf2'))+'.cfg');old=b'# keep this\ninput_overlay = "old.png"\nvideo_scale = "3"\n'
            if existed:cfg.parent.mkdir(parents=True);cfg.write_bytes(old)
            with patch.object(m,'CONFIG',config),patch.object(m,'OVERLAYS',overlays),patch.object(m.Path,'home',return_value=tmp),contextlib.redirect_stdout(io.StringIO()):
                m.install(release,False)
                self.assertFalse((overlays/'ZanycadeControls/test').exists())
                m.install(release,True)
                self.assertIn(b'input_overlay_next_btn = "5"',cfg.read_bytes())
                backup=next((tmp/'.local/share/zanycade/overlay-backups').iterdir())
                deployed=cfg.read_bytes();cfg.write_bytes(deployed+b'# later edit\n')
                with self.assertRaises(ValueError):m.restore(backup)
                cfg.write_bytes(deployed);m.restore(backup)
            self.assertEqual(cfg.exists(),existed)
            if existed:self.assertEqual(cfg.read_bytes(),old)
            self.assertTrue((overlays/'ZanycadeControls/test/sf2.cfg').exists())

    def test_existing_override_roundtrip(self):self.exercise(True)
    def test_new_override_roundtrip(self):self.exercise(False)
    def test_console_named_override_roundtrip(self):self.exercise(True,console=True)

if __name__=='__main__':unittest.main()
