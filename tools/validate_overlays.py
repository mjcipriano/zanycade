#!/usr/bin/env python3
"""Validate rendered overlay transparency, placement, original hashes and presets."""
import hashlib
import json
import sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw

def validate(folder):
    manifest=json.loads((folder/'manifest.json').read_text())
    assert manifest['viewport_change'] is False
    for g in manifest['games']:
        orig=folder/'originals'/g['original']
        assert hashlib.sha256(orig.read_bytes()).hexdigest()==g['original_sha256']
        before=Image.open(orig).convert('RGBA')
        play=Image.open(folder/g['states'][0]).convert('RGBA')
        full=Image.open(folder/g['states'][1]).convert('RGBA')
        assert before.size==play.size==full.size==(1920,1080)
        # Compare the visible result on both dark and white backgrounds. Ignore
        # RGB under fully transparent pixels, which browsers can normalize.
        mask=Image.new('L',before.size,255)
        x,y,w,h=g['sidebar'];ImageDraw.Draw(mask).rectangle((x-2,y-2,x+w+2,y+h+2),fill=0)
        for color in ['black','white']:
            bg=Image.new('RGBA',before.size,color)
            a=Image.alpha_composite(bg,before).convert('RGB')
            b=Image.alpha_composite(bg,play).convert('RGB')
            diff=ImageChops.difference(a,b)
            for channel in diff.split():assert ImageChops.multiply(channel,mask).getbbox() is None, g['slug']+' altered outside sidebar'
        # The game window stays transparent in normal mode. Help covers it
        # translucently, not by altering viewport dimensions.
        assert before.getpixel((960,540))[3]==play.getpixel((960,540))[3]==0
        assert 0<full.getpixel((960,700))[3]<255
        for x,y,w,h in g['protected_regions']:
            box=(x,y,x+w,y+h)
            assert ImageChops.difference(before.crop(box),play.crop(box)).getbbox() is None
        cfg=(folder/g['preset']).read_text()
        assert 'overlays = 2' in cfg
        for i,png in enumerate(g['states']):
            assert f'overlay{i}_overlay = "{png}"' in cfg
            assert f'overlay{i}_descs = 0' in cfg
        override=(folder/(g['slug']+'.override.cfg')).read_text()
        assert 'input_overlay_next_btn = "5"' in override
        assert not any(k in override for k in ['custom_viewport','video_scale','aspect_ratio'])
        print(g['slug']+': preserved originals, unchanged gameplay pixels, protected artwork, translucent help, two-state preset OK')
if __name__=='__main__':validate(Path(sys.argv[1]))
