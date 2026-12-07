#!/usr/bin/env python3
"""Annual Skills Review form (printable, fill-in) listing every hands-on skill by level.
Usage: python3 build_skills_review_xlsx.py <out.xlsx>"""
import sys
from pathlib import Path
import yaml
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule

CUR = Path(__file__).resolve().parents[2] / 'curriculum' / 'levels'
F = 'Arial'
thin = Side(style='thin', color='B0B7C3')
box = Border(left=thin, right=thin, top=thin, bottom=thin)
wrap = Alignment(wrap_text=True, vertical='top')
center = Alignment(horizontal='center', vertical='center', wrap_text=True)
plain = Alignment(vertical='top')
dark = PatternFill('solid', start_color='18202E')
band = PatternFill('solid', start_color='EEF1F5')
inp = PatternFill('solid', start_color='FFFDE7')
SCALE = [(1, 'Seen it', 'Has watched it done and knows what it is for, but cannot do it yet.'),
         (2, 'Understands it', 'Can explain the steps and safety controls; does it with step-by-step help from a lead.'),
         (3, 'Performs it', 'Does it alone, safely, meeting every step on the sign-off sheet, without help. This is a pass.'),
         (4, 'Can teach it', 'Does it consistently and can coach and check another technician on it.')]


def cell(ws, r, c, v=None, bold=False, size=10, fill=None, align=wrap, color=None, border=True):
    x = ws.cell(row=r, column=c, value=v)
    x.font = Font(name=F, size=size, bold=bold, color=color)
    x.alignment = align
    if border:
        x.border = box
    if fill:
        x.fill = fill
    return x


def build(ws, levels, title, who):
    ws.page_setup.orientation = 'portrait'
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_options.horizontalCentered = True
    for col, w in zip('ABCDE', [13, 54, 8, 10, 34]):
        ws.column_dimensions[col].width = w
    cell(ws, 1, 1, title, bold=True, size=15, border=False, align=plain)
    cell(ws, 2, 1, 'Attach to the annual performance review. Rate each skill from what you have observed this year.', size=9, border=False, align=plain)
    r = 4
    for label in [f'{who}', 'Employee #', 'Current grade', 'Review period', 'Reviewer']:
        cell(ws, r, 1, label, bold=True, fill=band, align=plain)
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=5)
        for c in range(2, 6):
            cell(ws, r, c, fill=inp)
        r += 1
    r += 1
    cell(ws, r, 1, 'Proficiency scale', bold=True, size=11, border=False, align=plain); r += 1
    for n, name, meaning in SCALE:
        cell(ws, r, 1, f'{n}', bold=True, align=center, fill=band)
        cell(ws, r, 2, f'{name}: {meaning}')
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=5)
        r += 1
    cell(ws, r, 1, '3 is a pass for promotion. Supervisors look for mostly 4s. Leave blank if not observed this year. '
         '⚠ = critical safety skill: any safety deviation caps the rating at 2.', size=9, border=False)
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
    ws.row_dimensions[r].height = 26
    r += 2
    summary_rows = []
    first_data = None
    dv = DataValidation(type='whole', operator='between', formula1='1', formula2='4', allow_blank=True,
                        error='Enter 1, 2, 3 or 4', errorTitle='Proficiency')
    ws.add_data_validation(dv)
    for lv in levels:
        y = yaml.safe_load((CUR / lv / 'level.yaml').read_text())
        cell(ws, r, 1, f"{lv}: {y.get('title', lv)}", bold=True, size=11, fill=dark, color='FFFFFF')
        for c in range(2, 6):
            cell(ws, r, c, fill=dark)
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
        r += 1
        for c, h in enumerate(['Skill', f'What the {who.lower()} does', 'Critical', 'Rating (1-4)', 'Comments'], start=1):
            cell(ws, r, c, h, bold=True, fill=band, align=center if c in (3, 4) else wrap)
        r += 1
        start = r
        for s in y.get('skills') or []:
            cell(ws, r, 1, s['code'])
            cell(ws, r, 2, s['title'])
            cell(ws, r, 3, '⚠' if s.get('critical') else '', align=center)
            cell(ws, r, 4, None, align=center, fill=inp, bold=True)
            cell(ws, r, 5, None, fill=inp)
            ws.row_dimensions[r].height = 26
            r += 1
        end = r - 1
        dv.add(f'D{start}:D{end}')
        first_data = first_data or start
        summary_rows.append((lv, y.get('title', lv), start, end))
        r += 1
    # summary
    cell(ws, r, 1, 'Summary', bold=True, size=11, border=False, align=plain); r += 1
    heads = ['Level', 'Skills', 'Rated', 'At 4', 'At 3', 'Below 3', 'Average']
    for col, w in zip('ABCDEFG', [11, 58, 9, 7, 30, 3, 3]):
        pass
    cols = [1, 2, 3, 4, 5]
    cell(ws, r, 1, 'Level', bold=True, fill=band)
    cell(ws, r, 2, 'Skills · rated · at 4 · at 3 · below 3', bold=True, fill=band)
    cell(ws, r, 3, 'Average', bold=True, fill=band, align=center)
    cell(ws, r, 4, '% of 3+ at 4', bold=True, fill=band, align=center)
    cell(ws, r, 5, '', fill=band)
    r += 1
    tot = []
    for lv, t, a, b in summary_rows:
        rng = f'D{a}:D{b}'
        cell(ws, r, 1, lv, bold=True)
        cell(ws, r, 2, f'=ROWS({rng})&" skills · "&COUNT({rng})&" rated · "&COUNTIF({rng},4)&" at 4 · "&COUNTIF({rng},3)&" at 3 · "&COUNTIF({rng},"<3")&" below 3"')
        cell(ws, r, 3, f'=IF(COUNT({rng})=0,"",ROUND(AVERAGE({rng}),1))', align=center)
        cell(ws, r, 4, f'=IF(COUNTIF({rng},">=3")=0,"",COUNTIF({rng},4)/COUNTIF({rng},">=3"))', align=center).number_format = '0%'
        cell(ws, r, 5, '')
        tot.append(rng)
        r += 1
    allr = ','.join(tot)
    cell(ws, r, 1, 'All', bold=True, fill=band)
    cell(ws, r, 2, f'=COUNT({allr})&" rated · "&(COUNTIF({tot[0]},4)' + ''.join(f'+COUNTIF({x},4)' for x in tot[1:]) + ')&" at 4"', fill=band, bold=True)
    cell(ws, r, 3, f'=IF(COUNT({allr})=0,"",ROUND(AVERAGE({allr}),1))', align=center, fill=band, bold=True)
    fours = '+'.join(f'COUNTIF({x},4)' for x in tot)
    pass3 = '+'.join(f'COUNTIF({x},">=3")' for x in tot)
    c = cell(ws, r, 4, f'=IF(({pass3})=0,"",({fours})/({pass3}))', align=center, fill=band, bold=True)
    c.number_format = '0%'
    cell(ws, r, 5, '', fill=band)
    r += 2
    for label in ['Strengths', 'Skills to develop (below 3, or 3s that should be 4s)', 'Goals for next year', 'Other comments']:
        cell(ws, r, 1, label, bold=True, fill=band)
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
        r += 1
        for c in range(1, 6):
            cell(ws, r, c, fill=inp)
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
        ws.row_dimensions[r].height = 48
        r += 1
    r += 1
    for label in [f'{who} signature', 'Supervisor signature']:
        cell(ws, r, 1, label, bold=True, border=False)
        for c in range(2, 4):
            ws.cell(row=r, column=c).border = Border(bottom=thin)
        cell(ws, r, 4, 'Date', bold=True, border=False, align=center)
        ws.cell(row=r, column=5).border = Border(bottom=thin)
        ws.row_dimensions[r].height = 28
        r += 1
    ws.print_title_rows = None
    ws.freeze_panes = None


wb = Workbook()
build(wb.active, ['LT1', 'LT2', 'LT3', 'LT4', 'LT5'], 'Annual Performance Review: Technical Skills', 'Technician')
wb.active.title = 'Technician Skills Review'
build(wb.create_sheet('Manager Skills Review'), ['MGR'], 'Annual Performance Review: Manager Skills', 'Manager')
g = wb.create_sheet('How to use')
g.column_dimensions['A'].width = 100
lines = ['How to use this form',
         '1. Print the Technician Skills Review (or fill it in on screen) for each technician once a year, with the performance review.',
         '2. Rate every skill you have observed this year: 1 Seen it, 2 Understands it, 3 Performs it, 4 Can teach it. Leave a skill blank if you have not seen it this year.',
         '3. Rate skills from earlier levels too: an LT3 technician should be reaching 4 on LT1 and LT2 skills.',
         '4. 3 is a pass and supports promotion. Supervisors look for mostly 4s. The summary shows the share of passed skills that are at 4.',
         '5. A safety deviation on a critical safety skill (⚠) caps that rating at 2 until the skill is observed again.',
         '6. In the training app, each technician\'s "Annual skills review" page fills this in from the supervisor\'s skill sign-offs and saves a copy for the year.']
for i, t in enumerate(lines, start=1):
    c = g.cell(row=i, column=1, value=t)
    c.font = Font(name=F, size=13 if i == 1 else 10, bold=i == 1)
    c.alignment = Alignment(wrap_text=True, vertical='top')
wb.save(sys.argv[1])
print('saved')
