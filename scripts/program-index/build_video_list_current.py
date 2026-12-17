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
PRESENTERS = ['Kyle McClelland', 'Chris Munford', 'Danny Smith', 'Matthew Berrett', 'Dillon Jackson', 'Les Banks', 'Other']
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
    ('Photos', 'Photos and clips you take for the videos go on the Shot List tab, not here: name each file by its shot number (12.jpg, 12.mp4, or 12-1.jpg, 12-2.jpg for a photo set), upload it to OneDrive, and paste the file name and OneDrive link in that tab\'s yellow columns (P and Q).'),
]
header(hw, 3, ['Step', 'What to do'], [8, 110])
for i, (n, t) in enumerate(steps, start=4):
    put(hw, i, [n, t])
header(hw, 12, ['Example row', 'Video ID: LT1-C03-L02    Video link: https://vimeo.com/123456789    Status: Published    (example link only)'], [8, 110])
hw['A14'] = 'Tips: one link per row; paste only the link, nothing else in that cell. Leave the cell empty until the video is uploaded. Do not change the Video ID column.'
hw['A14'].font = Font(name=F, size=10, italic=True)
j += 2
put(sm, j, ['Videos with a link', f'=COUNTA({rng("O")})'], bold=True)
put(sm, j + 1, ['Videos still without a link', f'=COUNTA({rng("B")})-COUNTA({rng("O")})'], bold=True)
SHOTS = SCR / 'shots.json'
if SHOTS.exists():
    sh = json.loads(SHOTS.read_text())
    vidinfo = {m['vid']: m for m in man}
    used = {}
    for x in sh['scenes']:
        for n in ([x['backdrop']] if x.get('backdrop') else []) + [i['num'] for i in x.get('shots', [])]:
            used.setdefault(n, [])
            if x['vid'] not in used[n]:
                used[n].append(x['vid'])
    # Shot list
    import os as _os
    PNG = ROOT / 'docs' / 'video-assets' / 'diagrams' / 'png'
    dfiles = {}
    if PNG.exists():
        from collections import defaultdict as _dd
        _g = _dd(list)
        for f in sorted(_os.listdir(PNG)):
            if f.endswith('.png') and f.split('-')[0].isdigit():
                _g[int(f.split('-')[0])].append(f)
        def _k(f):
            a, b = f[:-4].split('-', 1)
            n = ''.join(c for c in b if c.isdigit())
            return (int(n or 0), b)
        for n, fs in _g.items():
            fs.sort(key=_k)
            dfiles[n] = f"{fs[0]} to {fs[-1]} ({len(fs)} images, made by Claude)"
    sl = wb.create_sheet('Shot List', 2)
    sl['A1'] = 'Shot list: photos, clips, screen recordings and diagrams'
    sl['A1'].font = Font(name=F, size=16, bold=True)
    sl['A2'] = ('Each shot has one number. Name your file by that number (for example 12.jpg or 12.mp4; a photo set can be 12-1.jpg, 12-2.jpg ...). '
                'Upload it to OneDrive, then put the file name and the OneDrive link in the yellow columns and set Done. '
                'Best source (column I): Stock = licensed free stock (Pexels or Pixabay) found with the search words; Claude illustration = I draw it; '
                'Ours = you photograph or film it (red). Filter column I to see only what you must capture. '
                'Shots needed for LT1 come first (Priority = LT1); many are also reused in later levels. Who = Claude means I make it: a diagram set is a group of '
                'images named by shot number and part, for example 148-1.png, 148-2.png; the Scene Shots tab says which one each scene uses.')
    sl['A2'].font = Font(name=F, size=10, italic=True)
    SRCF = SCR / 'shot_sources.json'
    srcs = json.loads(SRCF.read_text()) if SRCF.exists() else {}
    header(sl, 4, ['Shot #', 'Priority', 'Type', 'Group', 'What it is', 'What to capture', 'Where', 'Who', 'Best source', 'Stock search words', 'How to get it', 'Clip length (sec)',
                   'Safety while filming', 'Number of videos', 'Used in videos', 'Your file name', 'OneDrive link', 'Done?', 'Notes'],
           [7, 8, 14, 16, 34, 60, 11, 14, 18, 30, 40, 9, 40, 9, 40, 18, 40, 9, 24])
    r = 5
    for it in sh['shots']:
        vids = used.get(it['num'], [])
        src = srcs.get(str(it['num'])) or ({'source': 'Claude diagram (done for LT1)' if it['priority'] == 'LT1' else 'Claude diagram', 'search': '', 'note': ''} if it['type'] == 'Diagram'
               else {'source': 'Ours: quick phone photo', 'search': '', 'note': 'Avatar backdrop; a stock photo of a similar space also works.'})
        put(sl, r, [it['num'], it['priority'], it['type'], it['group'], it['title'], it['capture'], it['location'], it['who'],
                    src['source'], src.get('search') or None, src.get('note') or None,
                    it.get('seconds') or None, it.get('safety') or None, len(vids), ', '.join(vids), dfiles.get(it['num']), None, None, None])
        for c in (16, 17, 18):
            sl.cell(row=r, column=c).fill = linkfill
        sl.cell(row=r, column=9).fill = PatternFill('solid', start_color={'Stock': 'E5F5EC', 'Claude illustration': 'E8F0FB'}.get(src['source'], 'FDECEA' if src['source'].startswith('Ours') or src['source'] == 'Screen recording' else 'F2F2F2'))
        r += 1
    slast = r - 1
    dv3 = DataValidation(type='list', formula1='"Done,Re-shoot,Not needed"', allow_blank=True)
    sl.add_data_validation(dv3); dv3.add(f'R5:R{slast}')
    sl.freeze_panes = 'C5'
    sl.auto_filter.ref = f'A4:S{slast}'
    # Scene by scene
    PJ = ROOT / 'docs' / 'video-assets' / 'diagrams' / 'parts.json'
    dpart = {(q['shot'], q['part']): q['id'] for q in json.loads(PJ.read_text())} if PJ.exists() else {}
    OV = PJ.parent / 'overrides.json'
    dover = json.loads(OV.read_text()) if OV.exists() else {}
    ss = wb.create_sheet('Scene Shots', 3)
    ss['A1'] = 'Scene by scene: what HeyGen shows'
    ss['A1'].font = Font(name=F, size=16, bold=True)
    ss['A2'] = ('One row per scene, in video order. "How to show" tells HeyGen the layout; "Shots" lists the shot numbers from the Shot List tab '
                '(the part in brackets says which part of a longer clip or which photo of a set). The words the avatar says are in the Presenter says column.')
    ss['A2'].font = Font(name=F, size=10, italic=True)
    header(ss, 4, ['Video ID', 'Scene', 'Speaker', 'How to show', 'Backdrop shot #', 'Shots (shot # and part)', 'Stock search (HeyGen library)',
                   'On-screen text', 'Presenter says', 'Seconds'], [16, 6, 18, 20, 10, 46, 26, 36, 70, 8])
    r = 5
    for x in sh['scenes']:
        sc = scripts[x['vid']]
        scene = next((y for y in sc['scenes'] if y['scene'] == x['scene']), {})
        shots = '; '.join((dover.get(f"{x['vid']}|{x['scene']}|{dpart.get((i['num'], i.get('part') or ''))}") or dpart.get((i['num'], i.get('part') or '')) or f"{i['num']}") + (f" ({i['part']})" if i.get('part') else '') for i in x.get('shots', []))
        put(ss, r, [x['vid'], x['scene'], scene.get('speaker') or sc.get('presenter'), x['show'], x.get('backdrop'), shots or None, x.get('stock') or None,
                    scene.get('on_screen'), scene.get('says'), scene.get('seconds')])
        r += 1
    ss.freeze_panes = 'C5'
    ss.auto_filter.ref = f'A4:J{r - 1}'
    # Shoot plan
    from collections import defaultdict
    plan = defaultdict(lambda: [0, 0, 0, 0, 0, 0])
    for it in sh['shots']:
        k = (it['priority'], it['location'])
        idx = {'Photo': 0, 'Photo set': 0, 'Video clip': 1, 'Screen recording': 2, 'Diagram': 3}.get(it['type'], 1)
        plan[k][idx] += 1
        if idx in (1, 2):
            plan[k][4] += int(it.get('seconds') or 0)
    sp = wb.create_sheet('Shoot Plan', 4)
    sp['A1'] = 'Shoot plan by place'
    sp['A1'].font = Font(name=F, size=16, bold=True)
    sp['A2'] = 'Do the LT1 rows first. Each place is one trip: take every photo and clip on the Shot List for that place and priority (filter the Shot List by Where and Priority).'
    sp['A2'].font = Font(name=F, size=10, italic=True)
    header(sp, 4, ['Priority', 'Where', 'Photos', 'Video clips', 'Screen recordings', 'Diagrams (Claude)', 'Clip minutes (approx)'], [10, 16, 10, 12, 16, 16, 18])
    r = 5
    for (pr, loc), v in sorted(plan.items(), key=lambda kv: (kv[0][0] != 'LT1', kv[0][1])):
        put(sp, r, [pr, loc, v[0], v[1], v[2], v[3], round(v[4] / 60)])
        r += 1
    put(sp, r, ['Total', '', f'=SUM(C5:C{r-1})', f'=SUM(D5:D{r-1})', f'=SUM(E5:E{r-1})', f'=SUM(F5:F{r-1})', f'=SUM(G5:G{r-1})'], bold=True)
    r += 3
    sp.cell(row=r - 1, column=1, value='Where each shot comes from (see Best source on the Shot List)').font = Font(name=F, size=13, bold=True)
    header(sp, r, ['Priority', 'Best source', 'Shots', 'Clip minutes (approx)', '', '', ''], [10, 16, 10, 12, 16, 16, 18])
    tally = defaultdict(lambda: [0, 0])
    for it in sh['shots']:
        if it['num'] <= 5:
            src = 'Ours: quick phone photo'
        elif it['type'] == 'Diagram':
            src = 'Claude diagram'
        else:
            src = srcs.get(str(it['num']), {}).get('source', 'Unsorted')
        tally[(it['priority'], src)][0] += 1
        if it['type'] in ('Video clip', 'Screen recording') and not src.startswith('Claude'):
            tally[(it['priority'], src)][1] += int(it.get('seconds') or 0)
    for (pr, src), v in sorted(tally.items(), key=lambda kv: (kv[0][0] != 'LT1', kv[0][1])):
        r += 1
        put(sp, r, [pr, src, v[0], round(v[1] / 60) or None])
        if src.startswith('Ours') or src == 'Screen recording':
            for c in (1, 2, 3, 4):
                sp.cell(row=r, column=c).fill = PatternFill('solid', start_color='FDECEA')
    sp.column_dimensions['B'].width = 26
    # HeyGen instructions
    hg = wb.create_sheet('HeyGen Instructions', 1)
    hg['A1'] = 'How HeyGen puts each video together'
    hg['A1'].font = Font(name=F, size=16, bold=True)
    header(hg, 3, ['Step', 'Instructions'], [8, 120])
    lines = [
        ('Setup', 'Avatars: each presenter (Kyle McClelland, Chris Munford, Danny Smith, Matthew Berrett, Les Banks, Dillon Jackson) has a HeyGen avatar and voice, made with that person\'s recorded consent. Use the avatar of the person in the Speaker column of the Scene Shots tab for each scene. Most scenes are the video\'s presenter; some scenes have a second person (for example Dillon demonstrating while Danny presents) and use that person\'s avatar and voice. If a clip was filmed with that person\'s live sound, use the clip\'s sound instead.'),
        ('Setup', 'Format: 16:9, 1080p. Font Arial (or the company brand font), white text with a dark band for lower thirds. Keep the same intro and closing card on every video.'),
        ('Setup', 'Files: every photo, clip, screen recording and diagram has a shot number on the Shot List tab. Its file name and OneDrive link are in columns P and Q of that tab. Download the shots a video needs before starting it.'),
        ('1', 'Start a new HeyGen video named with the Video ID (for example LT1-C11-L03). Make one HeyGen scene for each row of that video on the Scene Shots tab, in scene order.'),
        ('2', 'Paste the "Presenter says" text as the avatar\'s script for that scene. Do not reword it; the scripts were checked against the lessons and safety rules.'),
        ('3', 'Lay out the scene by the "How to show" column: Avatar = avatar full frame in front of the backdrop shot (column E). Avatar + asset = the shot fills the screen and the avatar sits in a lower corner (about one quarter of the frame). Asset, voice-over = only the shot is seen and the avatar\'s voice narrates; no avatar on screen.'),
        ('4', 'Put in the shots listed in column F. For a long clip, use the part named in brackets and trim it to the scene length (Seconds column). For a photo set, use the photo named in brackets; if there are several shots, show them one after another across the scene. Add a slow zoom to still photos.'),
        ('4b', 'Diagram images are named by shot and part (146-1.png, 148-2.png). Some have build-up versions with a letter: show the letter versions in order first, then the plain one (148-2a, 148-2b, 148-2c, 148-2d, then 148-2; 160-8a with the question only, then 160-8 with the answers after the pause). Images with a transparent background are overlays: place them over the footage and line up any arrows or circles with what they point at.'),
        ('5', 'If column G has a stock search phrase, use HeyGen\'s stock library for that scene instead of a company shot. Never use AI-generated footage of people doing lighting, electrical, ladder, lift or fall-protection work.'),
        ('Name', 'Company name: if a presenter or on-screen text names our company, it is only "HLWT" (said H-L-W-T). Never "Lighting Maintenance and Service", "LMS" or "Have Lights". The program is always the "International Lighting Academy". Most scripts say "our company"; keep that wording as written.'),
        ('6', 'Add the "On-screen text" as a text overlay. Text with a person\'s name and title is a lower third. Safety notices (for example "Qualified persons only...", "Company stance; your company decides its own", "Example figures only") must stay on screen for the whole scene they appear in.'),
        ('7', 'Check the video length against the Video length column on the Video List tab (within about 10%). Read the production notes for the video at the end of its block on the Scripts tab: they list blurring (logos, customer names, app branding) and other must-dos.'),
        ('8', 'Export as MP4, 1080p, named with the Video ID (LT1-C11-L03.mp4). Upload it to YouTube or Vimeo, paste the link in column O of the Video List tab, and set the status to Published.'),
        ('Review', 'Before publishing, a supervisor or Dillon Jackson watches every video that shows hands-on work and confirms it shows safe, correct practice.'),
        ('Missing shot', 'If a shot is not ready, leave that scene as Avatar in front of the backdrop and write the missing shot number in Link notes (Video List column P). Do not substitute a different product or an AI image.'),
    ]
    for i, (a_, b_) in enumerate(lines, start=4):
        put(hg, i, [a_, b_])
    want = ['Summary', 'HeyGen Instructions', 'How to add links', 'Video List', 'Shot List', 'Shoot Plan', 'Scene Shots', 'Scripts']
    wb._sheets = [wb[n] for n in want] + [x for x in wb._sheets if x.title not in want]
wb.save(sys.argv[1])
print('videos', len(man), 'scripts', len(scripts))
