#!/usr/bin/env python3
"""Training Video List from docs/video-scripts/manifest.json (made by rekey_videos.py) and the scripts.
Usage: python3 build_video_list_current.py <out.xlsx>"""
import json, sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parents[2]
SCR = ROOT / 'docs' / 'video-scripts'
man = json.loads((SCR / 'manifest.json').read_text())
PRESENTERS = ['Kyle McClelland', 'Chris Munford', 'Danny Smith', 'Matthew Berrett', 'Dillon Jackson', 'Other']
STATUSES = ['Script needed', 'Script needs update', 'Check script', 'Script drafted', 'Script approved', 'Recorded', 'Published']
TODO = {'Script needed': 'Write the script (scene idea in column I)', 'Script needs update': 'Update the script to match the lesson',
        'Check script': 'Check the script against the lesson', 'Script drafted': ''}
F = 'Arial'
thin = Side(style='thin', color='D0D5DD')
box = Border(left=thin, right=thin, top=thin, bottom=thin)
wrap = Alignment(wrap_text=True, vertical='top')
band = PatternFill('solid', start_color='EEF1F5')
fills = {'Script needed': 'FDECEA', 'Script needs update': 'FFF4E0', 'Check script': 'FFFBE6', 'Script drafted': 'E5F5EC'}

def header(ws, row, cols, widths):
    for i, (c, w) in enumerate(zip(cols, widths), start=1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font = Font(name=F, size=10, bold=True, color='FFFFFF')
        cell.fill = PatternFill('solid', start_color='18202E')
        cell.alignment, cell.border = Alignment(wrap_text=True, vertical='center'), box
        ws.column_dimensions[cell.column_letter].width = w

def put(ws, r, vals, bold=False, fill=None):
    for i, v in enumerate(vals, start=1):
        cell = ws.cell(row=r, column=i, value=v)
        cell.font, cell.alignment, cell.border = Font(name=F, size=10, bold=bold), wrap, box
        if fill:
            cell.fill = fill

scripts = {}
for m in man:
    f = SCR / f"{m['vid']}.json"
    if f.exists():
        scripts[m['vid']] = json.loads(f.read_text())

wb = Workbook()
ws = wb.active
ws.title = 'Video List'
ws['A1'] = 'Training videos and presenters'
ws['A1'].font = Font(name=F, size=16, bold=True)
ws['A2'] = ('One video per lesson, in course order. Each Video ID is one finished video; the scenes on the Scripts tab are its parts. '
            'Presenter and status have drop-downs. When a video is uploaded, paste its link in the yellow Video link column '
            '(column O) on that video\'s row and set the status to Published. Then upload this spreadsheet in the chat.')
ws['A2'].font = Font(name=F, size=10, italic=True)
cols = ['#', 'Video ID', 'Level', 'Course', 'Course title', 'Lesson', 'Lesson title', 'Minutes', 'Presenter', 'Scene and what to show',
        'Script status', 'To do', 'Video length (min:sec)', 'Video seconds',
        'Video link (paste the YouTube or Vimeo link here)', 'Link notes (optional)']
header(ws, 4, cols, [5, 16, 7, 10, 30, 7, 40, 8, 22, 60, 18, 34, 11, 9, 48, 30])
linkfill = PatternFill('solid', start_color='FFF8DB')
r = 5
for m in man:
    sc = scripts.get(m['vid'])
    secs = sum(int(x.get('seconds') or 0) for x in sc.get('scenes', [])) if sc else 0
    todo = 'Trim to a short course intro, or drop it' if m['lesson'] == 'intro' else TODO.get(m['status'], '')
    put(ws, r, [m['n'], m['vid'], m['level'], m['course'], m['course_title'], m['lesson'] if m['lesson'] in ('intro',) else (int(m['lesson']) if str(m['lesson']).isdigit() else m['lesson']),
                m['title'], m['minutes'], (sc or {}).get('presenter') or m['presenter'], m.get('outline') or '', m['status'], todo,
                f"{secs // 60}:{secs % 60:02d}" if secs else None, secs or None,
                m.get('video_url') or None, m.get('link_notes') or None])
    for c in (15, 16):
        ws.cell(row=r, column=c).fill = linkfill
    ws.cell(row=r, column=11).fill = PatternFill('solid', start_color=fills.get(m['status'], 'FFFFFF'))
    r += 1
last = r - 1
dv = DataValidation(type='list', formula1='"' + ','.join(PRESENTERS) + '"', allow_blank=True)
ws.add_data_validation(dv); dv.add(f'I5:I{last}')
dv2 = DataValidation(type='list', formula1='"' + ','.join(STATUSES) + '"', allow_blank=True)
ws.add_data_validation(dv2); dv2.add(f'K5:K{last}')
ws.freeze_panes = 'C5'
ws.auto_filter.ref = f'A4:P{last}'

st = wb.create_sheet('Scripts')
st['A1'] = 'Video scripts'
st['A1'].font = Font(name=F, size=16, bold=True)
st['A2'] = ('Every drafted video, scene by scene: who speaks, the scene and background, on-screen text, and the exact words the presenter says. '
            'Videos marked "update" or "check" on the Video List need their script compared with the lesson before recording.')
st['A2'].font = Font(name=F, size=10, italic=True)
header(st, 4, ['Video #', 'Video ID', 'Scene', 'Speaker', 'Scene / background', 'On-screen text', 'Presenter says', 'Seconds'],
       [7, 16, 6, 20, 45, 30, 80, 8])
r = 5
for m in man:
    sc = scripts.get(m['vid'])
    if not sc:
        continue
    secs = sum(int(x.get('seconds') or 0) for x in sc.get('scenes', []))
    cell = st.cell(row=r, column=1, value=f"#{m['n']}  {m['vid']}  {m['title']}  ({sc.get('presenter', m['presenter'])}, {secs // 60}:{secs % 60:02d})  [{m['status']}]")
    cell.font = Font(name=F, size=10, bold=True)
    for col in range(1, 9):
        st.cell(row=r, column=col).fill = band
    st.merge_cells(start_row=r, start_column=1, end_row=r, end_column=8)
    r += 1
    for x in sc.get('scenes', []):
        put(st, r, [m['n'], m['vid'], x.get('scene'), x.get('speaker'), x.get('background'), x.get('on_screen'), x.get('says'), x.get('seconds')])
        r += 1
    if sc.get('production_notes'):
        put(st, r, [m['n'], m['vid'], None, 'Production notes', sc['production_notes'], None, None, None])
        r += 1
    r += 1
st.freeze_panes = 'A5'

sm = wb.create_sheet('Summary', 0)
sm['A1'] = 'Video summary'
sm['A1'].font = Font(name=F, size=16, bold=True)
sm['A2'] = ('Counts and run times update from the Video List tab. Run time is the total of the scene seconds in each drafted script; '
            'videos without a script yet are estimated at the average length of the drafted ones.')
sm['A2'].font = Font(name=F, size=10, italic=True)
header(sm, 4, ['Presenter', 'Videos', 'Scripts drafted', 'Scripted run time (h:mm:ss)', 'Not yet scripted', 'Estimated total run time (h:mm:ss)'], [26, 10, 14, 20, 14, 22])
VL = "'Video List'"
rng = lambda c: f"{VL}!{c}5:{c}{last}"
first = 5
for k, p in enumerate(PRESENTERS, start=first):
    put(sm, k, [p, f'=COUNTIF({rng("I")},A{k})', f'=COUNTIFS({rng("I")},A{k},{rng("N")},">0")',
                f'=SUMIF({rng("I")},A{k},{rng("N")})/86400', f'=B{k}-C{k}', f'=(D{k}*86400+E{k}*$B${first + len(PRESENTERS) + 3})/86400'])
k = first + len(PRESENTERS)
put(sm, k, ['Total', f'=SUM(B{first}:B{k - 1})', f'=SUM(C{first}:C{k - 1})', f'=SUM(D{first}:D{k - 1})', f'=SUM(E{first}:E{k - 1})', f'=SUM(F{first}:F{k - 1})'], bold=True)
for r in range(first, k + 1):
    for c in (4, 6):
        sm.cell(row=r, column=c).number_format = '[h]:mm:ss'
put(sm, k + 3, ['Average drafted video (seconds)', f'=ROUND(AVERAGEIF({rng("N")},">0"),0)'], bold=True)
header(sm, k + 5, ['Script status', 'Videos', '', '', '', ''], [26, 10, 14, 20, 14, 22])
for j, st in enumerate(STATUSES, start=k + 6):
    put(sm, j, [st, f'=COUNTIF({rng("K")},A{j})'])
hw = wb.create_sheet('How to add links', 1)
hw['A1'] = 'How to add video links'
hw['A1'].font = Font(name=F, size=16, bold=True)
steps = [
    ('1', 'Record the video for one Video ID. All of its scenes (Scripts tab) go into one finished video.'),
    ('2', 'Name the file by its Video ID, for example LT1-C03-L02.mp4, and upload it to YouTube or Vimeo.'),
    ('3', 'Copy the video\'s link from YouTube or Vimeo (the Share link).'),
    ('4', 'On the Video List tab, find the row with that Video ID (column B) and paste the link in the yellow Video link column (column O).'),
    ('5', 'Set Script status (column K) to Published. Use Link notes (column P) for anything I should know, such as "re-shoot planned".'),
    ('6', 'Upload this spreadsheet in the chat whenever you have a batch of links. I put each link into its lesson on the website.'),
]
header(hw, 3, ['Step', 'What to do'], [8, 110])
for i, (n, t) in enumerate(steps, start=4):
    put(hw, i, [n, t])
header(hw, 11, ['Example row', 'Video ID: LT1-C03-L02    Video link: https://vimeo.com/123456789    Status: Published    (example link only)'], [8, 110])
hw['A13'] = 'Tips: one link per row; paste only the link, nothing else in that cell. Leave the cell empty until the video is uploaded. Do not change the Video ID column.'
hw['A13'].font = Font(name=F, size=10, italic=True)
j += 2
put(sm, j, ['Videos with a link', f'=COUNTA({rng("O")})'], bold=True)
put(sm, j + 1, ['Videos still without a link', f'=COUNTA({rng("B")})-COUNTA({rng("O")})'], bold=True)
wb.save(sys.argv[1])
print('videos', len(man), 'scripts', len(scripts))
