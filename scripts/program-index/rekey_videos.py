#!/usr/bin/env python3
"""Re-key the Nov 24 video manifest and scripts to the current curriculum layout.

Usage: python3 rekey_videos.py <old-manifest.json> <baseline-commit> <out-manifest.json>
For every current lesson: find its Nov 24 video (by lesson file, or by title for lessons that were
planned as "new" on Nov 24), compare the lesson text now with the text at the baseline commit, and
set a script status. Moves docs/video-scripts/<old vid>.json to the new video id.
"""
import json, re, subprocess, sys, difflib
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[2]
CUR = ROOT / 'curriculum'
SCR = ROOT / 'docs' / 'video-scripts'
old = json.loads(Path(sys.argv[1]).read_text())
BASE = sys.argv[2]
cmap = json.loads((Path(__file__).parent / 'code-map-2026-12-02-applied.json').read_text())
LEVELS = ['LT1', 'LT2', 'LT3', 'LT4', 'LT5', 'MGR']
CODE = re.compile(r'\b(?:LT[1-5]|MGR)-(?:C\d+[ab]?|S\d+|Q\d+)\b')

def front(t):
    m = re.match(r'^---\r?\n([\s\S]*?)\r?\n---\r?\n?([\s\S]*)$', t)
    return (yaml.safe_load(m.group(1)) or {}, m.group(2)) if m else ({}, t)

def norm(s):
    return re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()

def words(t):
    return CODE.sub('', front(t)[1]).split()

# old lesson text at the baseline, by file path
base_files = subprocess.run(['git', 'ls-tree', '-r', '--name-only', BASE, 'curriculum/levels'], cwd=ROOT,
                            capture_output=True, text=True).stdout.split()
def base_text(lesson_id):
    code, f = lesson_id.split('/')
    p = next((x for x in base_files if x.endswith(f'/courses/{code}/lessons/{f}.md')), None)
    return subprocess.run(['git', 'show', f'{BASE}:{p}'], cwd=ROOT, capture_output=True, text=True).stdout if p else None

by_file, by_title, overview = {}, {}, {}
for v in old:
    if v['lesson_id']:
        by_file.setdefault(v['lesson_id'].split('/')[1], []).append(v)
    elif v['lesson'] == 'new':
        by_title[norm(v['title'])] = v
    elif v['lesson'] == 'all':
        overview[norm(v['course_title'])] = v
used, out = set(), []
out.append(dict(next(v for v in old if v['vid'] == 'INTRO-01'), status='Script drafted', change='', old_vid='INTRO-01'))
used.add('INTRO-01')
for L in LEVELS:
    for cdir in sorted((CUR / 'levels' / L / 'courses').iterdir()):
        c = yaml.safe_load((cdir / 'course.yaml').read_text())
        files = [f for f in (c.get('lessons') or []) if (cdir / 'lessons' / f).exists()]
        # a Nov 24 course-overview script whose course now has written lessons becomes a course intro
        ov = overview.get(norm(c['title'])) or next((v for k, v in overview.items() if v['vid'] not in used
                                                     and difflib.SequenceMatcher(None, k, norm(c['title'])).ratio() >= 0.7), None)
        if ov:
            used.add(ov['vid'])
            out.append(dict(ov, vid=f"{c['code']}-INTRO", level=L, course=c['code'], course_title=c['title'], lesson='intro',
                            title=c['title'] + ' (course intro)', minutes=None, lesson_id=None, old_vid=ov['vid'],
                            status='Check script', change='Was a course overview written before the lessons existed; trim to a short intro or drop.'))
        for i, f in enumerate(files, start=1):
            stem = f[:-3]
            meta, _ = front((cdir / 'lessons' / f).read_text())
            now = (cdir / 'lessons' / f).read_text()
            row = dict(vid=f"{c['code']}-L{i:02d}", level=L, course=c['code'], course_title=c['title'], lesson=str(i),
                       title=meta.get('title', stem), minutes=meta.get('minutes'), lesson_id=f"{c['code']}/{stem}",
                       outline=(meta.get('video_suggestion') or '').strip(), presenter=None, old_vid=None)
            cands = [v for v in by_file.get(stem, []) if v['vid'] not in used]
            cands.sort(key=lambda v: cmap.get(v['course'], v['course']) != c['code'])
            v = cands[0] if cands else by_title.get(norm(row['title']))
            if v and v['vid'] in used:
                v = None
            fuzzy = False
            if not v:  # renamed lesson file: closest unused old title (lessons and planned lessons)
                best = max(((difflib.SequenceMatcher(None, norm(x['title']), norm(row['title'])).ratio(), x) for x in old
                            if x['vid'] not in used and x['lesson'] != 'all' and x['vid'] != 'INTRO-01'), default=(0, None), key=lambda t: t[0])
                if best[0] >= 0.72:
                    v, fuzzy = best[1], True
            if not v:
                row.update(status='Script needed', change='New lesson since Nov 24')
                out.append(row); continue
            used.add(v['vid'])
            row.update(presenter=v['presenter'], old_vid=v['vid'])
            if fuzzy and v['lesson_id']:
                row.update(status='Script needs update', change='Lesson replaced or rewritten since Nov 24; the old script is a starting point')
            elif not v['lesson_id']:
                row.update(status='Check script', change='Script was written from an outline on Nov 24; the lesson is now written')
            else:
                was = base_text(v['lesson_id'])
                a, b = words(was or ''), words(now)
                ratio = difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() if was else 0
                if ratio >= 0.995:
                    row.update(status='Script drafted', change='')
                elif ratio >= 0.9:
                    row.update(status='Check script', change=f'Minor lesson edits since Nov 24 ({round((1 - ratio) * 100)}% changed)')
                else:
                    row.update(status='Script needs update', change=f'Lesson rewritten or expanded since Nov 24 ({round((1 - ratio) * 100)}% changed)')
            if v['title'] != row['title']:
                row['change'] = (row['change'] + '; ' if row['change'] else '') + f"title was \"{v['title']}\""
            out.append(row)

# presenters for new lessons: the course's usual presenter, else the program default
lead = {}
for r in out:
    if r['presenter']:
        lead.setdefault(r['course'], []).append(r['presenter'])
for r in out:
    if not r['presenter']:
        ps = lead.get(r['course'])
        r['presenter'] = max(set(ps), key=ps.count) if ps else ('Kyle McClelland' if r['level'] == 'MGR' else 'Danny Smith')
for n, r in enumerate(out, start=1):
    r['n'] = n
retired = [v for v in old if v['vid'] not in used]

# move script files to new ids (two passes so a new id can reuse an old one)
tmp = SCR / '_rekey'
tmp.mkdir(exist_ok=True)
for f in SCR.glob('*.json'):
    f.rename(tmp / f.name)
def recode(s):
    return CODE.sub(lambda m: cmap.get(m.group(0), m.group(0)), s) if isinstance(s, str) else s
for r in out:
    if r['old_vid'] and (tmp / f"{r['old_vid']}.json").exists():
        d = json.loads((tmp / f"{r['old_vid']}.json").read_text())
        d.update(vid=r['vid'], course=r['course'], title=r['title'], old_vid=r['old_vid'])
        for s in d.get('scenes', []):
            for k in ('on_screen', 'says', 'background'):
                s[k] = recode(s.get(k))
        (SCR / f"{r['vid']}.json").write_text(json.dumps(d, indent=1, ensure_ascii=False))
        (tmp / f"{r['old_vid']}.json").unlink()
(SCR / 'retired').mkdir(exist_ok=True)
for f in tmp.glob('*.json'):
    f.rename(SCR / 'retired' / f.name)
tmp.rmdir()
Path(sys.argv[3]).write_text(json.dumps(out, indent=1, ensure_ascii=False))
import collections
print(len(out), 'videos;', dict(collections.Counter(r['status'] for r in out)), '; retired', [v['vid'] for v in retired])
