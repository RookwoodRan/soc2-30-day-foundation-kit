"""Build workbook/soc2-foundation-workbook.xlsx from the CSV sources.

The CSVs are the source of truth (they diff cleanly in Git). The workbook is the
working view for the client: editable status columns, dates that follow the
engagement start date, and live coverage counts.

Usage:  python3 scripts/build_workbook.py [YYYY-MM-DD start date, e.g., 2027-01-04]
"""
from criteria import CRITERIA
import csv
import sys
import datetime as dt
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule, CellIsRule
from openpyxl.utils import get_column_letter
sys.path.insert(0, str(Path(__file__).parent))

ROOT = Path(__file__).resolve().parent.parent
START = dt.date.fromisoformat(sys.argv[1]) if len(
    sys.argv) > 1 else dt.date(2027, 1, 4)
OUT = ROOT / "workbook" / "soc2-foundation-workbook.xlsx"

F = "Arial"
H_FILL = PatternFill("solid", fgColor="1F3A2E")
H_FONT = Font(name=F, bold=True, color="FFFFFF", size=10)
BODY = Font(name=F, size=10)
INPUT = PatternFill("solid", fgColor="FFF2CC")
BLUE = Font(name=F, size=10, color="0000FF")
thin = Side(style="thin", color="D0D0D0")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical="top")


def header(ws, row, names, widths):
    for i, (n, w) in enumerate(zip(names, widths), 1):
        c = ws.cell(row=row, column=i, value=n)
        c.font, c.fill, c.alignment, c.border = H_FONT, H_FILL, Alignment(
            wrap_text=True, vertical="center"), BOX
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = ws.cell(row=row + 1, column=3)


def body(c):
    c.font, c.alignment, c.border = BODY, WRAP, BOX


wb = Workbook()

# ---------- Read Me ----------
rm = wb.active
rm.title = "Read Me"
rm.column_dimensions["A"].width = 110
notes = [
    ("Fernwright Labs SOC 2 Foundation Workbook (fictional company)",
     Font(name=F, bold=True, size=14)),
    ("Built from the CSV files in the repo by scripts/build_workbook.py. Edit the CSVs and rebuild for structural changes.", BODY),
    ("", BODY),
    ("What to edit", Font(name=F, bold=True, size=11)),
    ("Yellow cells are inputs. Everything else is a formula or reference data.", BODY),
    ("Tracker: change the engagement start date in B2; every start and due date moves with it.", BODY),
    ("Tracker: set Status (column M) to Not started, In progress, Done or Blocked. Overdue flags and % complete update on their own.", BODY),
    ("Controls: update Day 30 status (column N) as controls go live. The Coverage tab recounts.", BODY),
    ("", BODY),
    ("Tabs", Font(name=F, bold=True, size=11)),
    ("Controls: 72 controls (63 core plus 9 AI overlay) mapped to SOC 2 Security and Confidentiality criteria.", BODY),
    ("Coverage: each in-scope criterion with its control count and how many are implemented. Any GAP is highlighted red.", BODY),
    ("Tracker: the 30-day milestone plan with owners, dependencies and exit criteria.", BODY),
    ("", BODY),
    ("Criteria names on the Coverage tab are short paraphrases, not AICPA wording.",
     Font(name=F, italic=True, size=9)),
]
for i, (t, f) in enumerate(notes, 1):
    c = rm.cell(row=i, column=1, value=t)
    c.font = f

# ---------- Controls ----------
ctrls = list(csv.DictReader(
    (ROOT / "03-controls" / "control-matrix.csv").open(encoding="utf-8")))
cw = wb.create_sheet("Controls")
cols = list(ctrls[0].keys())
nice = ["Control ID", "Domain", "Control name", "Description", "Owner", "Frequency", "Type",
        "Automation", "Evidence", "Evidence source", "SOC 2 criteria", "Policy", "AI framework ref", "Day 30 status", "Match key (helper)"]
widths = [10, 12, 28, 60, 26, 14, 12, 12, 34, 22, 18, 8, 28, 14, 18]
header(cw, 1, nice, widths)
for r, c in enumerate(ctrls, 2):
    for j, k in enumerate(cols, 1):
        cell = cw.cell(row=r, column=j, value=c[k])
        body(cell)
    cw.cell(row=r, column=14).fill = INPUT
    h = cw.cell(row=r, column=15, value=f'="; "&K{r}&";"')
    body(h)
    h.font = Font(name=F, size=9, color="808080")
last_c = len(ctrls) + 1
dv = DataValidation(
    type="list", formula1='"Implemented,In progress,Planned"', allow_blank=False)
cw.add_data_validation(dv)
dv.add(f"N2:N{last_c}")
cw.auto_filter.ref = f"A1:O{last_c}"

# ---------- Coverage ----------
cv = wb.create_sheet("Coverage")
header(cv, 1, ["Criterion", "Summary (paraphrased)",
       "Controls mapped", "Implemented", "Coverage"], [11, 48, 16, 14, 12])
for r, (crit, name) in enumerate(CRITERIA, 2):
    vals = [crit, name,
            f'=COUNTIF(Controls!$O$2:$O${last_c},"*; {crit};*")',
            f'=COUNTIFS(Controls!$O$2:$O${last_c},"*; {crit};*",Controls!$N$2:$N${last_c},"Implemented")',
            f'=IF(C{r}=0,"GAP","Covered")']
    for j, v in enumerate(vals, 1):
        body(cv.cell(row=r, column=j, value=v))
lc = len(CRITERIA) + 1
cv.conditional_formatting.add(f"E2:E{lc}", CellIsRule(operator="equal", formula=[
                              '"GAP"'], fill=PatternFill("solid", fgColor="F4CCCC")))
s = lc + 2
summary = [("Criteria in scope", f"=COUNTA(A2:A{lc})", "0"),
           ("Criteria with a GAP", f'=COUNTIF(E2:E{lc},"GAP")', "0"),
           ("Controls implemented by Day 30",
            f'=COUNTIF(Controls!N2:N{last_c},"Implemented")/COUNTA(Controls!A2:A{last_c})', "0%"),
           ("Controls automated or hybrid", f'=(COUNTIF(Controls!H2:H{last_c},"Automated")+COUNTIF(Controls!H2:H{last_c},"Hybrid"))/COUNTA(Controls!A2:A{last_c})', "0%")]
for i, (k, f, fmt) in enumerate(summary):
    a = cv.cell(row=s + i, column=2, value=k)
    a.font = Font(name=F, bold=True, size=10)
    b = cv.cell(row=s + i, column=3, value=f)
    b.font = BODY
    b.number_format = fmt

# ---------- Tracker ----------
tasks = list(csv.DictReader(
    (ROOT / "04-tracker" / "30-day-milestone-tracker.csv").open(encoding="utf-8")))
tw = wb.create_sheet("Tracker")
tw["A1"] = "30-day SOC 2 foundation plan: Fernwright Labs (fictional)"
tw["A1"].font = Font(name=F, bold=True, size=12)
tw["A2"] = "Engagement start date"
tw["A2"].font = Font(name=F, bold=True, size=10)
tw["B2"] = START
tw["B2"].number_format = "ddd mmm d, yyyy"
tw["B2"].fill = INPUT
tw["B2"].font = BLUE
tw["D2"] = "% complete"
tw["D2"].font = Font(name=F, bold=True, size=10)
HR = 4
first = HR + 1
last = HR + len(tasks)
tw["E2"] = f'=COUNTIF(M{first}:M{last},"Done")/COUNTA(A{first}:A{last})'
tw["E2"].number_format = "0%"
tw["E2"].font = BODY
tw["F2"] = "Overdue"
tw["F2"].font = Font(name=F, bold=True, size=10)
tw["G2"] = f'=COUNTIF(N{first}:N{last},"Overdue")'
tw["G2"].font = BODY
tnames = ["ID", "Week", "Workstream", "Task", "Owner", "Start day", "Due day", "Start date", "Due date",
          "Deliverable", "Exit criteria", "Depends on", "Status", "Flag", "Meeting"]
header(tw, HR, tnames, [7, 6, 12, 46, 22, 8,
       8, 13, 13, 28, 36, 12, 12, 10, 16])
for r, t in enumerate(tasks, first):
    vals = [t["id"], int(t["week"]), t["workstream"], t["task"], t["owner"], int(t["start_day"]), int(t["due_day"]),
            f"=$B$2+F{r}-1", f"=$B$2+G{r}-1", t["deliverable"], t["exit_criteria"], t["depends_on"], "Not started",
            f'=IF(AND(M{r}<>"Done",I{r}<TODAY()),"Overdue","")', t["meeting"]]
    for j, v in enumerate(vals, 1):
        c = tw.cell(row=r, column=j, value=v)
        body(c)
    tw.cell(row=r, column=8).number_format = "ddd mmm d"
    tw.cell(row=r, column=9).number_format = "ddd mmm d"
    tw.cell(row=r, column=13).fill = INPUT
    if t["meeting"]:
        for j in range(1, 16):
            tw.cell(row=r, column=j).font = Font(name=F, size=10, bold=True)
dv2 = DataValidation(
    type="list", formula1='"Not started,In progress,Done,Blocked"')
tw.add_data_validation(dv2)
dv2.add(f"M{first}:M{last}")
tw.conditional_formatting.add(f"A{first}:O{last}", FormulaRule(
    formula=[f'$M{first}="Done"'], fill=PatternFill("solid", fgColor="D9EAD3")))
tw.conditional_formatting.add(f"A{first}:O{last}", FormulaRule(
    formula=[f'$M{first}="Blocked"'], fill=PatternFill("solid", fgColor="F4CCCC")))
tw.conditional_formatting.add(f"N{first}:N{last}", CellIsRule(
    operator="equal", formula=['"Overdue"'], font=Font(name=F, bold=True, color="C00000")))
tw.freeze_panes = f"E{first}"
tw.auto_filter.ref = f"A{HR}:O{last}"
note = tw.cell(row=last + 2, column=1, value="Milestone 2 falls on Tuesday (day 16) because day 15 is Martin Luther King Jr. Day in the US when the plan starts Jan 4, 2027. If you change the start date, check holidays again.")
note.font = Font(name=F, italic=True, size=9)

wb.move_sheet("Tracker", offset=-1)
OUT.parent.mkdir(exist_ok=True)
wb.save(OUT)
print("Wrote", OUT.relative_to(ROOT))
