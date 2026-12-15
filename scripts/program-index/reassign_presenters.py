#!/usr/bin/env python3
"""Reassign video presenters (Dec 15): the program lead takes safety and mindset videos; the operations
manager and the lead technician take the technical ones. Kyle's and Chris's videos stay as they are.
Updates docs/video-scripts/manifest.json and each script's presenter and speakers."""
import json, re
from pathlib import Path

SCR = Path(__file__).resolve().parents[2] / 'docs' / 'video-scripts'
MATT, DANNY, LEAD = 'Matthew Berrett', 'Danny Smith', 'Dillon Jackson'
KEEP = {'Kyle McClelland', 'Chris Munford'}
SAFETY_MINDSET = {'LT1-C01', 'LT1-C02', 'LT1-C03', 'LT1-C04', 'LT1-C05', 'LT1-C06', 'LT1-C07', 'LT1-C08', 'LT1-C09',
                  'LT2-C01', 'LT2-C02', 'LT3-C01', 'LT3-C06', 'LT3-C14', 'LT3-C15', 'LT4-C01', 'LT4-C13', 'LT5-C01', 'LT5-C07'}
HANDS_ON = {'LT1-C10', 'LT1-C11', 'LT2-C05', 'LT2-C06', 'LT2-C07', 'LT2-C08', 'LT2-C09', 'LT2-C12', 'LT3-C02', 'LT3-C03',
            'LT3-C08', 'LT3-C09', 'LT3-C10', 'LT3-C11', 'LT3-C12', 'LT3-C13', 'LT3-C17', 'LT4-C06', 'LT4-C07', 'LT4-C08',
            'LT4-C14', 'LT5-C10'}
LESSON = {'LT2-C03-L07': MATT}  # calling a job for safety
FIRST = {MATT: 'Matthew', DANNY: 'Danny', LEAD: 'Dillon'}
OLD_LEAD = ('Senior technician (TBD)', 'Senior technician')


def target(r, current):
    if current in KEEP:
        return current
    if r['vid'] in LESSON:
        return LESSON[r['vid']]
    if r['course'] in SAFETY_MINDSET:
        return MATT
    if r['course'] in HANDS_ON:
        return LEAD
    if r['course'].startswith(('LT', 'Intro')):
        return DANNY
    return current


def rename_text(t, old, new):
    if not isinstance(t, str) or old == new:
        return t
    t = t.replace(old, new)
    if old in FIRST and new in FIRST:
        t = re.sub(r'\b' + FIRST[old] + r'\b', FIRST[new], t)
    if old in OLD_LEAD:
        t = re.sub(r'\bSenior tech(nician)?\b(?! \(TBD\))', FIRST[new] if new in FIRST else new, t)
    return t


man = json.loads((SCR / 'manifest.json').read_text())
moves = {}
for r in man:
    f = SCR / f"{r['vid']}.json"
    d = json.loads(f.read_text()) if f.exists() else None
    cur = (d or {}).get('presenter') or r['presenter']
    new = target(r, cur)
    r['presenter'] = new
    for o in OLD_LEAD:  # the lead technician is now named everywhere
        if r['presenter'] == o:
            r['presenter'] = LEAD
    if d:
        olds = {cur} | set(OLD_LEAD)
        d['presenter'] = r['presenter']
        for s in d.get('scenes', []):
            sp = s.get('speaker')
            if sp in olds:
                s['speaker'] = LEAD if sp in OLD_LEAD and sp != cur else r['presenter']
            for k in ('background', 'on_screen', 'says'):
                for o in olds:
                    nn = LEAD if o in OLD_LEAD and o != cur else r['presenter']
                    if k == 'says':  # only self-introductions in spoken lines
                        if o in FIRST and nn in FIRST and o != nn:
                            s[k] = s[k].replace("I'm " + FIRST[o], "I'm " + FIRST[nn]) if s.get(k) else s.get(k)
                    else:
                        s[k] = rename_text(s.get(k), o, nn)
        if d.get('production_notes'):
            for o in olds:
                d['production_notes'] = rename_text(d['production_notes'], o, LEAD if o in OLD_LEAD and o != cur else r['presenter'])
        f.write_text(json.dumps(d, indent=1, ensure_ascii=False))
    if cur != r['presenter']:
        moves[(cur, r['presenter'])] = moves.get((cur, r['presenter']), 0) + 1
(SCR / 'manifest.json').write_text(json.dumps(man, indent=1, ensure_ascii=False))
print(moves)
