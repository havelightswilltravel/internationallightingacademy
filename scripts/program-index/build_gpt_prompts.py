#!/usr/bin/env python3
"""Build 'docs/ChatGPT Image Prompts - LT1.xlsx' from docs/video-assets/gpt-prompts-lt1.json.
Usage: python3 build_gpt_prompts.py"""
import json
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parents[2]
items = json.loads((ROOT / 'docs' / 'video-assets' / 'gpt-prompts-lt1.json').read_text())
F = 'Arial'
thin = Side(style='thin', color='D0D5DD')
box = Border(left=thin, right=thin, top=thin, bottom=thin)
wrap = Alignment(wrap_text=True, vertical='top')
yellow = PatternFill('solid', start_color='FFF8DB')

STYLE = ('I am making still images for a lighting-maintenance technician training course. For every image I ask for in '
         'this chat: photorealistic photo, 16:9 landscape, natural realistic lighting, a real-looking United States commercial '
         'setting (warehouse, retail store, parking lot, service truck, shop). Workers wear safety glasses and the PPE the scene '
         'calls for and work safely and correctly. No logos, brand names, company names, license plates or readable text, labels '
         'or numbers anywhere in the image. People are ordinary workers; faces are not the focus. Make one image per request.')

def hdr(ws, row, cols, widths):
    for i, (c, w) in enumerate(zip(cols, widths), start=1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font = Font(name=F, size=10, bold=True, color='FFFFFF')
        cell.fill = PatternFill('solid', start_color='18202E')
        cell.alignment, cell.border = Alignment(wrap_text=True, vertical='center'), box
        ws.column_dimensions[cell.column_letter].width = w

wb = Workbook()
hw = wb.active
hw.title = 'How to use'
hw['A1'] = 'ChatGPT image prompts for LT1'
hw['A1'].font = Font(name=F, size=16, bold=True)
steps = [
    ('1', 'Open ChatGPT and start a new chat. Paste the style message below first, exactly as written. It keeps every image in the same look.'),
    ('2', 'On the Prompts tab, start at the top: rows marked \"Start here\" are images used in 3 or more scenes, \"Next\" in 2. Copy one prompt (column F) and paste it. Make one image at a time.'),
    ('3', 'Check the image against column H ("Check before using"). AI often gets equipment details wrong. If something is off, reply in the chat with the fix, for example "the ladder is too steep; make the base one quarter of the height out from the wall".'),
    ('4', 'Download the image and save it with the name in column D (for example 19-1.png). Upload it to the OneDrive folder "Photos and videos from Claude".'),
    ('5', 'Mark it Done in column J. When a batch is done, upload this spreadsheet in the Claude chat and I will match the files to the scenes.'),
    ('Text', 'ChatGPT garbles words and numbers in pictures, so the prompts never ask for them. Column G lists any words HeyGen should add on top as a text overlay.'),
    ('Mistakes', 'Images whose title starts with "Mistake" show what NOT to do. HeyGen adds a red X over them.'),
    ('Not for', 'Do not use AI images to show hands-on technique step by step (lockout, harness tie-off, meter use, wiring). Those stay on your shoot list.'),
    ('Rights', 'Images you make with ChatGPT can be used in your training videos. Do not upload other people\'s photos to ChatGPT to copy them.'),
]
hdr(hw, 3, ['Step', 'What to do'], [10, 120])
r = 4
for a, b in steps:
    for i, v in enumerate((a, b), start=1):
        c = hw.cell(row=r, column=i, value=v)
        c.font, c.alignment, c.border = Font(name=F, size=11), wrap, box
    r += 1
r += 1
hw.cell(row=r, column=1, value='Style message (paste first)').font = Font(name=F, size=12, bold=True)
c = hw.cell(row=r + 1, column=1, value=STYLE)
hw.merge_cells(start_row=r + 1, start_column=1, end_row=r + 1, end_column=2)
c.font, c.alignment, c.fill, c.border = Font(name=F, size=11), wrap, yellow, box
hw.row_dimensions[r + 1].height = 90

ws = wb.create_sheet('Prompts')
hdr(ws, 1, ['Priority', 'Scenes', 'Shot #', 'Save as', 'What it is', 'Prompt (paste into ChatGPT)', 'Words HeyGen adds on top', 'Check before using',
            'Used in (video, scene)', 'Done?', 'Notes'], [11, 8, 8, 11, 30, 80, 30, 40, 30, 9, 24])
prio_fill = {'Start here': PatternFill('solid', start_color='D9F2E3'), 'Next': PatternFill('solid', start_color='FFF8DB'),
             'Later': PatternFill('solid', start_color='F2F4F7')}
def prio(n):
    return 'Start here' if n >= 3 else ('Next' if n == 2 else 'Later')
def shotkey(it):
    try:
        return int(str(it['shot']).split('-')[0])
    except ValueError:
        return 9999
items = sorted(items, key=lambda it: (-min(it.get('n_scenes', 1), 3), shotkey(it), it['id']))
r = 2
for it in items:
    if not it.get('prompt'):
        continue
    n = it.get('n_scenes', 1)
    vals = [prio(n), n, it['shot'], f"{it['id']}.png", it['title'], it['prompt'], it.get('overlay_text') or None, it.get('check') or None,
            it.get('used_in') or None, None, None]
    for i, v in enumerate(vals, start=1):
        c = ws.cell(row=r, column=i, value=v)
        c.font, c.alignment, c.border = Font(name=F, size=10, bold=(i in (1, 4))), wrap, box
    ws.cell(row=r, column=1).fill = prio_fill[prio(n)]
    ws.cell(row=r, column=6).fill = yellow
    if str(it['title']).lower().startswith('mistake'):
        ws.cell(row=r, column=5).font = Font(name=F, size=10, bold=True, color='C8312B')
    r += 1
dv = DataValidation(type='list', formula1='"Done,Redo,Skip"', allow_blank=True)
ws.add_data_validation(dv); dv.add(f'J2:J{r - 1}')
ws.freeze_panes = 'E2'
ws.auto_filter.ref = f'A1:K{r - 1}'
skips = [it for it in items if not it.get('prompt')]
if skips:
    sk = wb.create_sheet('Not for AI')
    hdr(sk, 1, ['Shot #', 'What', 'Why not an AI image', 'Used in'], [8, 40, 60, 40])
    for j, it in enumerate(skips, start=2):
        for i, v in enumerate([it['shot'], it.get('title'), it.get('skip'), it.get('used_in')], start=1):
            c = sk.cell(row=j, column=i, value=v)
            c.font, c.alignment, c.border = Font(name=F, size=10), wrap, box
out = ROOT / 'docs' / 'ChatGPT Image Prompts - LT1.xlsx'
wb.save(out)
print('images', r - 2, 'skipped', len(skips), out)
