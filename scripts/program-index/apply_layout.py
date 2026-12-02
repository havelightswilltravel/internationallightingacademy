#!/usr/bin/env python3
"""Apply the approved program layout to the curriculum folders.

Usage: python3 scripts/program-index/apply_layout.py <layout-dir> <placement.json> [<repo-root>]

<layout-dir> holds layout.json and code-map.json written by build_review_xlsx.py.
Rebuilds curriculum/levels/LT1..LT5 in the new order with new course, question and skill codes:
  - existing courses are copied (splits take their own lessons and questions);
  - lessons removed from a course move to the added course named in MOVE_LESSONS;
  - added courses get a course.yaml stub (title, hours, description) to be written;
  - every old course/skill code mentioned in curriculum text is rewritten to its new code.
Run it once on a clean tree (git makes it reversible).
"""
import json
import re
import shutil
import sys
from pathlib import Path

import yaml

lay_dir = Path(sys.argv[1])
placement = json.loads(Path(sys.argv[2]).read_text())
root = Path(sys.argv[3]) if len(sys.argv) > 3 else Path(__file__).resolve().parents[2]
CUR = root / 'curriculum'
LEVELS = ['LT1', 'LT2', 'LT3', 'LT4', 'LT5']
layout = json.loads((lay_dir / 'layout.json').read_text())
code_map = json.loads((lay_dir / 'code-map.json').read_text())

# Questions that go with each split part / moved lesson (by old question number).
SPLIT_QUESTIONS = {'LT2-C04a': [1, 2, 3, 4, 5, 6, 7, 16], 'LT2-C04b': [8, 9, 10, 11, 12, 13, 14, 15, 17, 18, 19, 20, 21, 22]}
MOVE_LESSONS = {'LT1-C06': ('ADD:recycling', [12, 13, 14, 15, 17])}

# text code map: old course and skill codes -> new codes (split base maps to its first part)
text_map = dict(code_map)
text_map['LT2-C04'] = code_map['LT2-C04a']
text_map.pop('LT2-C04a', None)
text_map.pop('LT2-C04b', None)
pat = re.compile(r'\b(' + '|'.join(sorted(map(re.escape, text_map), key=len, reverse=True)) + r')\b')


def remap(text):
    return pat.sub(lambda m: text_map[m.group(1)], text)


class Dumper(yaml.SafeDumper):
    pass


def _str(d, s):
    if '\n' in s or len(s) > 100:
        return d.represent_scalar('tag:yaml.org,2002:str', s, style='>' if '\n' not in s else '|')
    return d.represent_scalar('tag:yaml.org,2002:str', s)


Dumper.add_representer(str, _str)


def dump(obj, path):
    path.write_text(yaml.dump(obj, Dumper=Dumper, sort_keys=False, allow_unicode=True, width=100))


old_levels = {lvl: yaml.safe_load((CUR / 'levels' / lvl / 'level.yaml').read_text()) for lvl in LEVELS}
old_course_dir = {}
for lvl in LEVELS:
    for d in (CUR / 'levels' / lvl / 'courses').iterdir():
        old_course_dir[d.name] = d
old_skills = {s['code']: s for lvl in LEVELS for s in old_levels[lvl]['skills']}

stage = CUR / 'levels.new'
if stage.exists():
    shutil.rmtree(stage)

moved_q = {}  # ADD:x -> list of question dicts
for src, (dest, nums) in MOVE_LESSONS.items():
    c = yaml.safe_load((old_course_dir[src] / 'course.yaml').read_text())
    moved_q[dest] = [q for q in c['quiz']['questions'] if int(q['id'].rsplit('Q', 1)[1]) in nums]

lesson_adds = {}  # new course code -> list of lesson additions
for lvl in LEVELS:
    for item in layout[lvl]:
        if item['kind'] == 'lesson':
            lesson_adds.setdefault(item['new_code'].rstrip(' +'), []).append(item)

adds = placement['additions']
skills_layout = json.loads((lay_dir / 'layout-skills.json').read_text())
for lvl in LEVELS:
    ldir = stage / lvl
    (ldir / 'courses').mkdir(parents=True)
    for item in layout[lvl]:
        if item['kind'] == 'lesson':
            continue
        new = item['new_code']
        cdir = ldir / 'courses' / new
        (cdir / 'lessons').mkdir(parents=True)
        if not item['add']:
            base = item['code'][:-1] if item['code'].endswith(('a', 'b')) and item['code'][:-1] in old_course_dir else item['code']
            src = old_course_dir[base]
            c = yaml.safe_load((src / 'course.yaml').read_text())
            files = [l['id'].split('/', 1)[1] + '.md' for l in item['lessons']]
            for f in files:
                (cdir / 'lessons' / f).write_text(remap((src / 'lessons' / f).read_text()))
            qs = c.get('quiz', {}).get('questions', [])
            if item['code'] in SPLIT_QUESTIONS:
                keep = SPLIT_QUESTIONS[item['code']]
                qs = [q for q in qs if int(q['id'].rsplit('Q', 1)[1]) in keep]
            if base in MOVE_LESSONS:
                drop = MOVE_LESSONS[base][1]
                qs = [q for q in qs if int(q['id'].rsplit('Q', 1)[1]) not in drop]
            qs = json.loads(remap(json.dumps(qs)))
            for i, q in enumerate(qs, start=1):
                q['id'] = f'{new}-Q{i:02d}'
            out = dict(code=new, title=item['title'], order=int(new[-2:]), estimated_hours=item['hours'])
            for k in ('description', 'objectives'):
                if k in c:
                    out[k] = json.loads(remap(json.dumps(c[k])))
            out['lessons'] = files
            if qs:
                quiz = {k: v for k, v in c['quiz'].items() if k != 'questions'}
                quiz['questions'] = qs
                if quiz.get('questions_per_attempt', 0) > len(qs):
                    quiz['questions_per_attempt'] = len(qs)
                out['quiz'] = quiz
        else:
            a = adds[item['code'][4:]]
            out = dict(code=new, title=item['title'], order=int(new[-2:]), estimated_hours=item['hours'],
                       status='to be written', description=a['covers'], objectives=[], lessons=[])
            # lessons moved in from another course
            for src_code, (dest, _) in MOVE_LESSONS.items():
                if dest == item['code']:
                    spec = placement['remove_lessons'][src_code]
                    srcdir = old_course_dir[src_code]
                    srcc = yaml.safe_load((srcdir / 'course.yaml').read_text())
                    for n in spec['lessons']:
                        f = srcc['lessons'][n - 1]
                        (cdir / 'lessons' / f).write_text(remap((srcdir / 'lessons' / f).read_text()))
                        out['lessons'].append(f)
                    qs = json.loads(remap(json.dumps(moved_q[dest])))
                    for i, q in enumerate(qs, start=1):
                        q['id'] = f'{new}-Q{i:02d}'
                    out['quiz'] = dict(pass_score=80, questions_per_attempt=min(10, len(qs)), questions=qs)
        if new in lesson_adds:
            out['lessons_to_add'] = [dict(title=l['title'], hours=l['hours'], covers=adds[l['code'][4:]]['covers']) for l in lesson_adds[new]]
        dump(out, cdir / 'course.yaml')

    lv = dict(old_levels[lvl])
    ov = (placement.get('level_overrides') or {}).get(lvl, {})
    lv['typical_duration_months'] = ov.get('months', lv.get('typical_duration_months'))
    lv['requirements'] = dict(lv['requirements'], min_ojt_hours=ov.get('ojt', lv['requirements'].get('min_ojt_hours')))
    sk = []
    for s in skills_layout[lvl]:
        o = json.loads(remap(json.dumps(old_skills[s['code']])))
        o['code'] = s['new_code']
        sk.append(o)
    lv['skills'] = sk
    for k in ('description', 'outcomes'):
        lv[k] = json.loads(remap(json.dumps(lv[k])))
    dump(lv, ldir / 'level.yaml')

# swap in
for lvl in LEVELS:
    shutil.rmtree(CUR / 'levels' / lvl)
    shutil.move(str(stage / lvl), str(CUR / 'levels' / lvl))
stage.rmdir()

# rewrite codes everywhere else in the curriculum (library, hiring, manager module, README)
n = 0
for p in list(CUR.rglob('*.md')) + list(CUR.rglob('*.yaml')):
    rel = p.relative_to(CUR).parts
    if rel[0] == 'levels' and rel[1] in LEVELS:
        continue  # already recoded while copying
    t = p.read_text()
    t2 = remap(t)
    if t2 != t:
        p.write_text(t2)
        n += 1
print('applied layout;', n, 'other files recoded')
