"""Split Matthew Berrett's videos with Les Banks (Dec 17). Matthew keeps the mindset, culture, first-aid,
aerial, public-site, industrial-site and leadership courses; Les takes the hazard-specific safety courses
(ladders and fall protection, heat/cold/hazmat, lamp recycling, public-site hazards, attics, lockout, arc flash).
Each course stays with one presenter. Updates the manifest and each script's presenter, speakers, lower thirds
and self-introductions."""
import json, re
from pathlib import Path

SCR = Path(__file__).resolve().parents[2] / 'docs' / 'video-scripts'
MATT, LES = 'Matthew Berrett', 'Les Banks'
LES_COURSES = {'LT1-C04', 'LT1-C05', 'LT1-C06', 'LT1-C07', 'LT1-C08', 'LT1-C09', 'LT3-C06', 'LT4-C13'}
LES_TITLE = 'Safety Trainer'  # placeholder until confirmed

man = json.loads((SCR / 'manifest.json').read_text())
n = 0
for r in man:
    if r['presenter'] != MATT or r['course'] not in LES_COURSES:
        continue
    r['presenter'] = LES
    f = SCR / f"{r['vid']}.json"
    d = json.loads(f.read_text())
    d['presenter'] = LES
    for s in d['scenes']:
        if s.get('speaker') == MATT:
            s['speaker'] = LES
        for k in ('background', 'on_screen'):
            t = s.get(k)
            if isinstance(t, str):
                t = re.sub(r'Matthew Berrett, [A-Z][A-Za-z ]+', f'{LES}, {LES_TITLE}', t)
                t = t.replace(MATT, LES)
                t = re.sub(r'\bMatthew\b', 'Les', t)
                s[k] = t
        if isinstance(s.get('says'), str):
            s['says'] = s['says'].replace("I'm Matthew Berrett", "I'm Les Banks").replace("I'm Matthew", "I'm Les")
    if d.get('production_notes'):
        d['production_notes'] = re.sub(r'\bMatthew\b', 'Les', d['production_notes'].replace(MATT, LES))
    f.write_text(json.dumps(d, indent=1, ensure_ascii=False))
    n += 1
(SCR / 'manifest.json').write_text(json.dumps(man, indent=1, ensure_ascii=False))
print('moved', n)
