import importlib.util
from pathlib import Path
import unittest
s=importlib.util.spec_from_file_location('controls',Path(__file__).resolve().parents[1]/'build_game_controls.py')
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class ControlsTests(unittest.TestCase):
    def build(self, override=None):
        return m.build([{'path':'arcade/clone.zip','system':'arcade','title':'Clone'}],{}, {'parent':{'input':{'buttons':'2'},'action_labels':{'BUTTON1':'Fire'}}}, {'schema_version':1,'games':override or {}})
    def test_no_parent_guess(self):
        r=self.build()[0];self.assertIsNone(r['reference_button_count']);self.assertEqual(r['reference_actions'],{});self.assertIsNone(r['led_channels'])
    def test_unknown_override_rejected(self):
        with self.assertRaises(ValueError):self.build({'arcade/missing.zip':{}})
    def test_unverified_led_rejected(self):
        with self.assertRaises(ValueError):self.build({'arcade/clone.zip':{'led_channels':[1]}})
    def test_invalid_channel_rejected(self):
        for ch in ([16],[True],[1,1]):
            with self.assertRaises(ValueError):self.build({'arcade/clone.zip':{'led_channels':ch,'verification':'cabinet_tested','evidence':['test']}})
    def test_verified_empty_means_off(self):
        self.assertEqual(self.build({'arcade/clone.zip':{'led_channels':[],'verification':'cabinet_tested','evidence':['test']}})[0]['led_channels'],[])
    def test_binding_requires_declared_action(self):
        with self.assertRaises(ValueError):self.build({'arcade/clone.zip':{'bindings':[{'player':1,'action':'fire','panel_button':'A','evidence':'test'}]}})
if __name__=='__main__':unittest.main()
