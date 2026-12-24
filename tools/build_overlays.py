#!/usr/bin/env python3
"""Build two-state overlay SVGs and RetroArch presets without touching a cabinet.

Existing PNGs are embedded unchanged; Chromium rasterizes the SVG composition.
Reviewed actions follow the exact selected core and physical cabinet bindings.
"""
import argparse
import base64
import hashlib
import html
import json
import re
from pathlib import Path
try:
    from PIL import ImageFont
    FONT=ImageFont.truetype('DejaVuSans.ttf',100)
except (ImportError,OSError):FONT=None

ROOT = Path(__file__).resolve().parents[1]
COLORS = {'red':'#f04558','blue':'#458dff','green':'#41dc9c','yellow':'#ffd34e','white/cyan':'#bcf6ff'}
# P1 button centers in the 210x290 sidebar, keyed by panel button.
P1_COORDS = {'Y':(65,105),'X':(109,81),'L':(157,69),'B':(65,155),'A':(109,131),'R':(157,119),'RT':(25,195)}
def text(x,y,value,size=24,anchor='middle',color='#ffffff'):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}">{html.escape(value)}</text>'
def circle(x,y,label,color,r=26):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#102337" stroke="{color}" stroke-width="5"/>'+text(x,y+8,label,23)
def svg(body,w=1920,h=1080):
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="DejaVu Sans, sans-serif">{body}</svg>'
def load_sources():
    layout=json.loads((ROOT/'overlays/layout.json').read_text())
    trace=json.loads((ROOT/'hardware/control-trace.json').read_text())
    colors={c['id']:COLORS[c['photographed_color']] for c in trace['controls']}
    return layout,colors

def fit(word,size,limit=41):
    """Shrink a word whose measured width would leave the button circle."""
    if len(word)<=5:return size
    if FONT is None:return size if len(word)<=7 else max(7,round(size*7.2/len(word),1))
    width=FONT.getlength(word)*size/100
    return size if width<=limit else max(7,round(size*limit/width,1))
def action_circle(x,y,label,color,r=23,limit=41):
    parts=label.split(' ')
    out=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#102337" stroke="{color}" stroke-width="3"/>'
    if len(parts)==2:
        out+=text(x,y-2,parts[0],fit(parts[0],11))+text(x,y+11,parts[1],fit(parts[1],11))
    else:out+=text(x,y+4,label,fit(label,10,limit))
    return out

def cabinet(layout,colors,mappings=None,player_notes=None,starts=None,trackball=True):
    """`starts` lists the stations whose Start button works; None draws Start with its station."""
    out=['<path d="M10 30 H2030 V450 L1645 825 H385 L10 450 Z" fill="#071421" fill-opacity="0.62" stroke="#92acc6" stroke-width="3"/>']
    for p,info in layout['players'].items():
        unused=mappings is not None and p not in mappings
        out.append('<g opacity="0.35">' if unused else '<g>')
        x,y=info['start'];out.append(text(x,y-58,p,33));start=circle(x,y,'',colors[p+'-Start'])+text(x,y+57,'START',18)
        if starts is None:out.append(start)
        x,y=info['joystick'];out += [f'<circle cx="{x}" cy="{y}" r="58" fill="#20384c" stroke="#71879b" stroke-width="2"/>',circle(x,y,'',info['joystick_color'],29),text(x,y+90,'MOVE',19)]
        for key,(x,y) in info['buttons'].items():
            label=(mappings or {}).get(p,{}).get(key)
            out.append(action_circle(x,y,label,colors[p+'-'+key]) if label else circle(x,y,key if mappings is None else '—',colors[p+'-'+key],23))
        x,y=info['select'];out += [circle(x,y,'',colors[p+'-Select'],19),text(x,y+42,p+' COIN / SELECT',18)]
        if unused:out.append(text(info['start'][0],220,(player_notes or {}).get(p,'NOT USED IN THIS GAME'),20))
        out.append('</g>')
        if starts is not None:out.append(f'<g opacity="{1 if p in starts else 0.35}">{start}</g>')
    for key,(x,y) in layout['utilities'].items():
        out += [circle(x,y,'',colors['Utility-'+key],20),text(x,y-36,key.upper(),15)]
    x,y=layout['trackball'];out += ['<g>' if trackball else '<g opacity="0.35">',circle(x,y,'','#41dc9c',62),text(x,y+99,'TRACKBALL',23),'</g>']
    out += [text(1024,760,'PLAYER-FACING VIEW',25),text(1024,809,'Front / outer-face coin buttons shown below',20)]
    return ''.join(out)

def sidebar(alpha,colors,mappings=None,note=None):
    out=[f'<rect x="1" y="1" width="208" height="288" rx="12" fill="#091725" fill-opacity="{alpha}" stroke="#d2e9ff" stroke-opacity="0.4"/>',text(105,30,'PLAYER 1',18)]
    for k,(x,y) in P1_COORDS.items():
        label=(mappings or {}).get('P1',{}).get(k)
        if mappings is not None:out.append(action_circle(x,y,label or 'Unused',colors['P1-'+k],23 if label else 18,41 if label else 31))
        else:out.append(circle(x,y,k,colors['P1-'+k],18))
    if note:out.append(text(125,211,note,12))
    out += [text(105,238,'HOTKEY + RT',16),text(105,263,'CABINET GUIDE',14)]
    return ''.join(out)

def compact_sidebar(w,h,alpha,colors,mappings=None,note=None):
    """Narrow side strips: one row per used P1 button, with its panel position."""
    used=(mappings or {}).get('P1',{})
    if not used:raise ValueError('Compact sidebar needs reviewed P1 button actions')
    out=[f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="10" fill="#091725" fill-opacity="{alpha}" stroke="#d2e9ff" stroke-opacity="0.4"/>',text(w/2,24,'PLAYER 1',14)]
    order=[k for k in P1_COORDS if k in used];step=(h-94)/len(order)
    if step<44:raise ValueError('Compact sidebar is too short for its actions')
    for i,k in enumerate(order):
        top=38+i*step
        for key,(x,y) in P1_COORDS.items():
            cx,cy=6+(x-25)*0.27,top+(y-69)*0.27
            out.append(f'<circle cx="{cx:.1f}" cy="{cy+4:.1f}" r="{5.5 if key==k else 3}" fill="{colors["P1-"+k] if key==k else "#102337"}" stroke="{"#ffffff" if key==k else "#71879b"}" stroke-width="1"/>')
        parts=used[k].split(' ')
        for j,part in enumerate(parts):out.append(text(52,top+(24 if len(parts)==1 else 17+15*j),part,14,'start'))
    if note:out.append(text(w/2,h-44,note,11))
    out+=[text(w/2,h-27,'HOTKEY + RT',12),text(w/2,h-11,'FULL GUIDE',11)]
    return ''.join(out)

def within(a,b):
    x,y,w,h=a;X,Y,W,H=b
    return x>=X and y>=Y and x+w<=X+W and y+h<=Y+H

def overlaps(a,b):
    x,y,w,h=a;X,Y,W,H=b
    return x<X+W and X<x+w and y<Y+H and Y<y+h

def build(source,output,release_name="v1",placements_file=None):
    if not re.fullmatch(r"[A-Za-z0-9_-]+",release_name):raise ValueError("Invalid release name")
    if output.exists() and any(output.iterdir()):raise ValueError('Use a new empty output directory; prior builds are preserved.')
    output.mkdir(parents=True,exist_ok=True)
    layout,colors=load_sources()
    placements=json.loads((placements_file or ROOT/'overlays/placements.json').read_text())
    catalog={g['id']:g for g in json.loads((ROOT/'controls/game-controls.json').read_text())['games']}
    records=[]
    (output/'cabinet-guide.svg').write_text(svg(cabinet(layout,colors),2048,930))
    for game in placements['games']:
        record=catalog[game['id']]
        mappings=None
        if record['verification'] in ('input_reviewed','source_reviewed','cabinet_tested') and (record['bindings'] or game.get('stations')):
            mappings={}
            for binding in record['bindings']:
                mappings.setdefault('P'+str(binding['player']),{})
                if binding['panel_button'] in ('Start','Select'):continue
                mappings['P'+str(binding['player'])][binding['panel_button']]=record['actions'][binding['action']]
        for p in game.get('stations',[]):
            if mappings is not None:mappings.setdefault(p,{})  # a station can be active with the joystick alone
        rect=game['sidebar']
        if not within(rect,game['safe_region']) or any(overlaps(rect,p) for p in game['protected_regions']):raise ValueError('Unsafe guide placement: '+game['slug'])
        src=source/game['original'];raw=src.read_bytes()
        original=output/'originals'/game['original'];original.parent.mkdir(exist_ok=True);original.write_bytes(raw)
        image=f'<image width="1920" height="1080" xlink:href="data:image/png;base64,{base64.b64encode(raw).decode()}"/>'
        x,y,w,h=rect
        style=game.get('sidebar_style','panel')
        if style=='panel':
            panel=sidebar(placements['background_alpha'],colors,mappings,game.get('sidebar_note'));size=(210,290)
        elif style=='compact':
            panel=compact_sidebar(w,h,placements['background_alpha'],colors,mappings,game.get('sidebar_note'));size=(w,h)
        else:raise ValueError('Unknown sidebar style: '+game['slug'])
        mini=f'<g transform="translate({x} {y}) scale({w/size[0]} {h/size[1]})">{panel}</g>'
        heading=game['title'].upper()+' · CABINET CONTROLS';header=text(960,117,heading,min(35,round(1700/len(heading)/.72)))+text(960,160,'HOTKEY + RT: close guide  •  Pause separately',22)
        if game.get('guide_note'):header+=text(960,195,game['guide_note'],min(20,round(1700/(len(game['guide_note'])*.55),1)))
        full='<rect x="80" y="65" width="1760" height="950" rx="22" fill="#091725" fill-opacity="0.62"/>'+header+'<g transform="translate(140 205) scale(0.8)">'+cabinet(layout,colors,mappings,game.get('player_notes'),game.get('starts'),game.get('trackball',True))+'</g>'+text(960,1000,'Button numbers from the installed core • action names not found • physical test pending' if record['verification']=='input_reviewed' else 'Game actions from installed-core source and configuration • physical test pending' if mappings else 'Physical button labels • game-action assignments awaiting verification',20)
        slug=game['slug']
        (output/f'{slug}-sidebar.svg').write_text(svg(panel,*size))
        for state,layer in [('play',mini),('help',mini+full)]:
            (output/f'{slug}-{state}.svg').write_text(svg(image+layer))
        cfg='overlays = 2\n'
        for i,state in enumerate(['play','help']):
            cfg+=f'overlay{i}_name = "{state}"\noverlay{i}_overlay = "{slug}-{state}.png"\noverlay{i}_full_screen = true\noverlay{i}_descs = 0\n'
        (output/f'{slug}.cfg').write_text(cfg)
        (output/f'{slug}.override.cfg').write_text(
            '# Merge into the existing selected core/game override after backing it up.\n'
            f'input_overlay = "/opt/retropie/configs/all/retroarch/overlay/ZanycadeControls/{release_name}/{slug}.cfg"\n'
            'input_overlay_enable = "true"\ninput_overlay_opacity = "1.000000"\n'
            'input_overlay_auto_rotate = "false"\ninput_overlay_next_btn = "5"\n')
        records.append({**game,'original_sha256':hashlib.sha256(raw).hexdigest(),'preset':slug+'.cfg','states':[slug+'-play.png',slug+'-help.png'],'action_bindings':record['verification'],'game_actions':mappings})
    manifest={'schema_version':1,'release':release_name,'status':'built; not activated','retroarch':'1.8.8 / 9552f87','viewport_change':False,'toggle':{'input_overlay_next_btn':'5','existing_input_enable_hotkey_btn':'4'},'games':records}
    (output/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    cards=''.join(f'<option value="{g["slug"]}">{html.escape(g["title"])}</option>' for g in records)
    (output/'index.html').write_text('''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Zanycade overlay preview</title><style>body{background:#101b2a;color:#ecf4ff;font:17px system-ui;margin:24px auto;max-width:1300;padding:0 16px}button,select{font:inherit;padding:10px;margin:0 8px 14px 0}img{width:100%;background:repeating-conic-gradient(#24354a 0% 25%,#1c2b3e 0% 50%) 50%/32px 32px;border:1px solid #567}p{color:#b8cce0}</style><h1>Cabinet control overlays</h1><select aria-label="Game" id="game">'''+cards+'''</select><button id="toggle">Show full cabinet guide</button><button id="original">Show original</button><img id="preview" alt="Game bezel with cabinet controls"><p>Checkerboard marks transparent gameplay area. The viewport stays unchanged. Action labels follow reviewed mappings for the selected emulator core; physical testing is pending. The full guide does not pause gameplay.</p><script>let help=false,original=false;const game=document.getElementById('game'),img=document.getElementById('preview');function draw(){img.src=original?'originals/'+game.value+'.png':game.value+(help?'-help.png':'-play.png');document.getElementById('toggle').textContent=help?'Return to sidebar guide':'Show full cabinet guide';document.getElementById('original').textContent=original?'Show guides':'Show original'}game.onchange=draw;document.getElementById('toggle').onclick=()=>{help=!help;original=false;draw()};document.getElementById('original').onclick=()=>{original=!original;draw()};draw();</script></html>''')
    return manifest
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--source-dir',type=Path,required=True);p.add_argument('--output-dir',type=Path,required=True);p.add_argument('--release-name',default='v1');p.add_argument('--placements',type=Path);a=p.parse_args()
    print(json.dumps(build(a.source_dir,a.output_dir,a.release_name,a.placements),indent=2))
