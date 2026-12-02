#!/usr/bin/env python3
"""Build the Course Review reader (an artifact page) from the curriculum.

Usage: python3 scripts/program-index/build_reader.py <out-dir>
Writes <out-dir>/index.html, <out-dir>/data/program.json and <out-dir>/data/c/<CODE>.json.
The page reads flags and "reviewed" marks from the artifact's db (collections `flags`, `reviewed`).
"""
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
CUR = ROOT / 'curriculum'
out = Path(sys.argv[1])
(out / 'data' / 'c').mkdir(parents=True, exist_ok=True)
for f in (out / 'data' / 'c').glob('*.json'):
    f.unlink()

LEVELS = ['LT1', 'LT2', 'LT3', 'LT4', 'LT5', 'MGR']
YEAR = {'LT1': 'Year 1', 'LT2': 'Year 1', 'LT3': 'Year 2', 'LT4': 'Year 2', 'LT5': 'Year 2', 'MGR': 'Staff only'}


def front(text):
    m = re.match(r'^---\r?\n([\s\S]*?)\r?\n---\r?\n?([\s\S]*)$', text)
    if not m:
        return {}, text
    return yaml.safe_load(m.group(1)) or {}, m.group(2)


program = {'levels': []}
for lvl in LEVELS:
    ldir = CUR / 'levels' / lvl
    lv = yaml.safe_load((ldir / 'level.yaml').read_text())
    courses = []
    for cdir in sorted((ldir / 'courses').iterdir()):
        c = yaml.safe_load((cdir / 'course.yaml').read_text())
        lessons = []
        files = [f for f in (c.get('lessons') or []) if (cdir / 'lessons' / f).exists()]
        for i, f in enumerate(files, start=1):
            meta, body = front((cdir / 'lessons' / f).read_text())
            lessons.append(dict(id=f"{c['code']}/{f[:-3]}", n=i, title=meta.get('title', f), minutes=meta.get('minutes'),
                                video=(meta.get('video_suggestion') or '').strip(), body=body.strip()))
        qs = (c.get('quiz') or {}).get('questions') or []
        quiz = [dict(id=q['id'], type=q.get('type', 'single'), q=q['q'], choices=q.get('choices', []),
                     answer=q.get('answer'), explanation=q.get('explanation', ''), ref=q.get('ref', '')) for q in qs]
        status = 'to be written' if not lessons else ('being written' if c.get('status') or c.get('lessons_to_add') else 'draft')
        (out / 'data' / 'c' / f"{c['code']}.json").write_text(json.dumps(dict(
            code=c['code'], title=c['title'], hours=c.get('estimated_hours'), description=(c.get('description') or '').strip(),
            objectives=c.get('objectives') or [], lessons=lessons, quiz=quiz,
            perAttempt=(c.get('quiz') or {}).get('questions_per_attempt'))))
        courses.append(dict(code=c['code'], title=c['title'], hours=c.get('estimated_hours') or 0, status=status,
                            questions=len(quiz), lessons=[dict(id=l['id'], n=l['n'], title=l['title'], minutes=l['minutes']) for l in lessons]))
    req = lv.get('requirements') or {}
    program['levels'].append(dict(code=lvl, title=lv.get('title', lvl), year=YEAR[lvl], months=lv.get('typical_duration_months'),
                                  ojt=req.get('min_ojt_hours'), description=(lv.get('description') or '').strip(),
                                  skills=[dict(code=s['code'], title=s['title'], critical=bool(s.get('critical'))) for s in lv.get('skills') or []],
                                  courses=courses))
(out / 'data' / 'program.json').write_text(json.dumps(program))
(out / 'index.html').write_text((Path(__file__).parent / 'reader.html').read_text())
tot = sum(c['hours'] for l in program['levels'] if l['code'] != 'MGR' for c in l['courses'])
print('reader built:', sum(len(l['courses']) for l in program['levels']), 'courses,', tot, 'technician hours')
