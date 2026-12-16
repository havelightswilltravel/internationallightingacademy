#!/usr/bin/env python3
"""Merge per-chunk shot tagging files into docs/video-scripts/shots.json with simple shot numbers.
Usage: python3 merge_shots.py scripts/program-index/shot-sources scripts/program-index/shot-sources/merges.json
chunk_dir holds <CHUNK>.json files ({items, scenes}); merges.json maps duplicate item keys to the key kept,
and may give replacement text: {"map": {dup: keep}, "items": {keep: {title, capture, ...}}}.
Numbering: the five avatar backdrops are 1-5, then shots used in LT1 (by place, then group), then all others."""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCR = ROOT / 'docs' / 'video-scripts'
man = json.loads((SCR / 'manifest.json').read_text())
order = {m['vid']: i for i, m in enumerate(man)}
level = {m['vid']: m['level'] for m in man}
cdir = Path(sys.argv[1])
mg = json.loads(Path(sys.argv[2]).read_text()) if len(sys.argv) > 2 else {'map': {}, 'items': {}}
mp = mg.get('map', {})

BACKDROPS = [
    ('BG-SHOP', 'Avatar backdrop: our shop or warehouse', 'Shop', 'Wide photo of the shop with shelving and parts, well lit, nobody in frame, no clutter in the middle third (the avatar stands there).'),
    ('BG-TRUCK', 'Avatar backdrop: beside our service truck', 'Truck', 'Wide photo beside our service truck with the doors open and shelving visible, daytime, no plate or customer names in frame.'),
    ('BG-OFFICE', 'Avatar backdrop: office desk or meeting room', 'Office/desk', 'Wide photo of an office or meeting room, tidy, no screens with real data, nobody in frame.'),
    ('BG-JOBSITE', 'Avatar backdrop: commercial building and lot lights', 'Job site', 'Wide photo of a commercial building exterior with parking-lot poles, no customer name, logo or address in frame (our own building is best).'),
    ('BG-LIFT', 'Avatar backdrop: scissor lift and boom truck in the yard', 'Lift yard', 'Wide photo of our scissor lift and boom truck parked in the yard, platform lowered, no one in frame.'),
]
items, scenes = {}, []
for f in sorted(cdir.glob('*.json')):
    if f.name in ('merges.json',) or f.name.startswith('_'):
        continue
    d = json.loads(f.read_text())
    if 'items' not in d:
        continue
    for it in d['items']:
        items[it['key']] = it
    scenes += d['scenes']
for k, v in mg.get('items', {}).items():
    items[k].update(v)

def canon(k):
    seen = set()
    while k in mp and k not in seen:
        seen.add(k)
        k = mp[k]
    return k

scenes.sort(key=lambda x: (order[x['vid']], x['scene']))
first, lt1 = {}, set()
for x in scenes:
    keys = ([x['backdrop']] if x.get('backdrop') else []) + [canon(i['key']) for i in x.get('items', [])]
    for k in keys:
        first.setdefault(k, (order[x['vid']], x['scene']))
        if level[x['vid']] in ('LT1', 'All'):
            lt1.add(k)
LOC = ['Shop', 'Truck', 'Lift yard', 'Job site', 'Office/desk', 'Any']
used = [k for k in first if not k.startswith('BG-')]
def sk(k):
    it = items[k]
    return (k not in lt1, it['type'] == 'Diagram', LOC.index(it['location']) if it['location'] in LOC else 9, it['group'], first[k])
num = {}
shots = []
for i, (k, t, loc, cap) in enumerate(BACKDROPS, start=1):
    num[k] = i
    shots.append({'num': i, 'priority': 'LT1', 'type': 'Photo', 'group': 'Avatar backdrops', 'title': t, 'capture': cap,
                  'location': loc, 'who': 'Matthew', 'seconds': 0, 'safety': ''})
for k in sorted(used, key=sk):
    it = items[k]
    n = len(shots) + 1
    num[k] = n
    shots.append({'num': n, 'priority': 'LT1' if k in lt1 else 'Later', 'type': it['type'], 'group': it['group'], 'title': it['title'],
                  'capture': it['capture'], 'location': it['location'], 'who': it['who'], 'seconds': it.get('seconds') or 0,
                  'safety': it.get('safety') or '', 'key': k})
out_scenes = []
for x in scenes:
    sh, seen = [], set()
    for i in x.get('items', []):
        n = num[canon(i['key'])]
        part = i.get('part') or ''
        if (n, part) in seen:
            continue
        seen.add((n, part))
        sh.append({'num': n, 'part': part})
    out_scenes.append({'vid': x['vid'], 'scene': x['scene'], 'show': x['show'], 'backdrop': num.get(x.get('backdrop')) if x.get('backdrop') else None,
                       'shots': sh, 'stock': x.get('stock') or ''})
(SCR / 'shots.json').write_text(json.dumps({'shots': shots, 'scenes': out_scenes}, indent=1, ensure_ascii=False))
print('shots', len(shots), 'LT1', sum(s['priority'] == 'LT1' for s in shots), 'scenes', len(out_scenes))
