"""Build the evaluation deliverables from presentation-notes.md.

Writes outputs/presentation-grades.xlsx, outputs/presentation-evaluations.pdf
and one outputs/groups/NN-slug.pdf per group. Per-group PDFs are student-facing:
they show only the professor grade, never the AI grade or the 1–5 scores.

Run: uv run --with openpyxl python project_eval/build_outputs.py
Needs pandoc and Google Chrome on PATH or in /Applications.
"""

from __future__ import annotations

import html
import re
import shutil
import subprocess
import tempfile
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent
NOTES = ROOT / "presentation-notes.md"
REVIEW_DIR = ROOT.parent / "presentation" / "project" / "review"
OUT = ROOT / "outputs"

COURSE = "Intro ML and AI"
PROFESSORS = "Roberto Henriques and Fernando Peres"
TITLE = "Project presentations: evaluation"
CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "google-chrome",
    "chromium",
]


@dataclass
class Group:
    number: str
    slug: str
    name: str
    project: str
    note: str
    members: list[tuple[str, str]]
    ai_grade: str
    professor_grade: str
    notes_md: str


def _timestamp() -> str:
    return datetime.now(UTC).strftime("%Y-%m-%d-%H-%M-%S")


def _review_index() -> dict[str, tuple[str, str]]:
    index = {}
    for path in sorted(REVIEW_DIR.glob("[0-9][0-9]-*.md")):
        m = re.search(r"^# (\d\d) · (.+?): project review$", path.read_text(), re.M)
        if m:
            index[m.group(2)] = (m.group(1), path.stem)
    return index


def _table_rows(md: str) -> list[list[str]]:
    rows = []
    for line in md.splitlines():
        if line.startswith("|") and not re.match(r"^\|\s*:?-", line):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows[1:]


def _find(pattern: str, text: str) -> str:
    m = re.search(pattern, text, re.M)
    if m is None:
        raise ValueError(f"pattern not found: {pattern}")
    return m.group(1)


def _grade_value(text: str) -> str:
    m = re.search(r"(\d+)\s*/\s*20", text) or re.search(r"\*\*(\d+)\*\*", text)
    return m.group(1) if m else text.replace("*", "").strip()


def parse() -> tuple[str, list[Group], list[list[str]], str]:
    text = NOTES.read_text()
    general = text.split("## General feedback (all groups)", 1)[1].split("\n---\n", 1)[0].strip()
    body, summary = text.split("## Summary of assessments", 1)
    summary_note = summary.strip().split("\n\n", 1)[0]
    index = _review_index()
    groups = []
    for sec in body.split("## Group: ")[1:]:
        sec = sec.split("\n---\n", 1)[0]
        name = sec.split("\n", 1)[0].strip()
        number, slug = index[name]
        project = _find(r"^\*\*Project:\*\* (.+)$", sec)
        note = m.group(1) if (m := re.search(r"^> (.+)$", sec, re.M)) else ""
        comp = sec.split("### Components", 1)[1].split("**Recommended grade", 1)[0]
        members = [(r[0], r[1]) for r in _table_rows(comp)]
        ai = _find(r"^- AI Grade: (.+)$", sec)
        prof = _find(r"^- Professor Grade: (.+)$", sec)
        notes_md = sec.split("### Notes", 1)[1].strip()
        groups.append(
            Group(number, slug, name, project, note, members, _grade_value(ai), _grade_value(prof), notes_md)
        )
    groups.sort(key=lambda g: g.number)
    return general, groups, _table_rows(summary), summary_note


# --- Excel -------------------------------------------------------------------


def build_xlsx(rows: list[list[str]], summary_note: str, stamp: str, path: Path) -> None:
    wb = Workbook()
    ws = wb.create_sheet("Grades", 0)
    wb.remove(wb.worksheets[1])
    ws.title = "Grades"
    navy, light, band = "1F3A5F", "E8EEF5", "F6F8FB"
    thin = Side(style="thin", color="C9D3DF")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    ws["A1"] = COURSE
    ws["A1"].font = Font(size=16, bold=True, color=navy)
    ws["A2"] = f"Professors: {PROFESSORS}"
    ws["A3"] = "Project presentations: grades"
    ws["A3"].font = Font(size=12, bold=True)
    ws["A4"] = f"Generated (UTC): {stamp}"
    ws["A4"].font = Font(italic=True, color="666666")

    headers = ["Group", "Component", "Student number", "Score (0–20)", "AI Grade", "Professor Grade"]
    hr = 6
    for col, h in enumerate(headers, 1):
        c = ws.cell(row=hr, column=col, value=h)
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=navy)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = border
    ws.row_dimensions[hr].height = 28

    def num(v: str):
        v = v.replace("*", "").strip()
        try:
            return float(v) if "." in v else int(v)
        except ValueError:
            return v

    shade, last_group = False, None
    for i, r in enumerate(rows, hr + 1):
        group, name, number, score, ai, prof = r
        if group != last_group:
            shade, last_group = not shade, group
        values = [group, name, num(number), num(score), num(ai), num(prof)]
        for col, v in enumerate(values, 1):
            c = ws.cell(row=i, column=col, value=v)
            c.border = border
            c.fill = PatternFill("solid", fgColor=light if shade else band)
            c.alignment = Alignment(horizontal="left" if col <= 2 else "center", vertical="center")
            if col == 4 and isinstance(v, float):
                c.number_format = "0.0"
            if col == 3 and isinstance(v, int):
                c.number_format = "0"
            if col == 6:
                c.font = Font(bold=True, color=navy)

    end = hr + len(rows)
    ws.cell(row=end + 2, column=1, value=summary_note).alignment = Alignment(wrap_text=True, vertical="top")
    ws.merge_cells(start_row=end + 2, start_column=1, end_row=end + 2, end_column=6)
    ws.row_dimensions[end + 2].height = 60
    for col, w in enumerate([18, 24, 16, 14, 14, 16], 1):
        ws.column_dimensions[get_column_letter(col)].width = w
    ws.freeze_panes = f"A{hr + 1}"
    ws.auto_filter.ref = f"A{hr}:F{end}"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(path)


# --- HTML / PDF --------------------------------------------------------------

CSS = """
@page { size: A4; margin: 18mm 16mm 20mm 16mm;
  @bottom-left { content: "Intro ML and AI · Project presentations"; font: 8pt 'Helvetica Neue', Arial, sans-serif; color: #7a8696; }
  @bottom-right { content: "Page " counter(page) " of " counter(pages); font: 8pt 'Helvetica Neue', Arial, sans-serif; color: #7a8696; } }
@page :first { @bottom-left { content: none; } @bottom-right { content: none; } }
:root { --navy: #1f3a5f; --accent: #2f6fb0; --muted: #6b7685; --line: #d6dde6; --band: #f4f7fa; }
* { box-sizing: border-box; }
body { font-family: 'Helvetica Neue', Arial, sans-serif; font-size: 10pt; line-height: 1.45; color: #1d2430; background: #fff; margin: 0; }
h1, h2, h3, h4, h5 { color: var(--navy); line-height: 1.2; break-after: avoid; }
h2 { font-size: 17pt; margin: 0; }
h3 { font-size: 13pt; margin: 18pt 0 6pt; border-bottom: 1.5pt solid var(--accent); padding-bottom: 3pt; }
h4 { font-size: 11pt; margin: 14pt 0 4pt; color: var(--accent); }
h5 { font-size: 10pt; margin: 8pt 0 2pt; color: var(--navy); font-style: italic; }
p { margin: 4pt 0; }
ul { margin: 3pt 0 6pt; padding-left: 16pt; }
li { margin: 2pt 0; }
table { width: 100%; border-collapse: collapse; margin: 6pt 0 10pt; font-size: 9pt; break-inside: auto; }
tr { break-inside: avoid; }
th { background: var(--navy); color: #fff; text-align: left; padding: 4pt 6pt; font-weight: 600; }
td { border-bottom: 0.6pt solid var(--line); padding: 4pt 6pt; vertical-align: top; }
tbody tr:nth-child(even) td { background: var(--band); }
blockquote { margin: 6pt 0; padding: 5pt 9pt; background: #fff7e6; border-left: 3pt solid #e0a100; color: #5a4a1f; font-size: 9pt; }
.cover { height: 250mm; display: flex; flex-direction: column; justify-content: center; }
.cover .kicker { color: var(--accent); font-size: 11pt; letter-spacing: .08em; text-transform: uppercase; font-weight: 600; }
.cover h1 { font-size: 30pt; margin: 8pt 0 14pt; }
.cover .meta { font-size: 11pt; color: #33404f; }
.cover .meta div { margin: 3pt 0; }
.cover .disclaimer { margin-top: 24pt; color: var(--muted); font-size: 9pt; max-width: 140mm; }
.doc-head { border-bottom: 1pt solid var(--line); padding-bottom: 6pt; margin-bottom: 12pt; display: flex; justify-content: space-between; color: var(--muted); font-size: 8.5pt; }
.doc-head strong { color: var(--navy); }
.page { break-before: page; }
.group-head { display: flex; align-items: center; gap: 10pt; margin-bottom: 4pt; }
.group-head .num { background: var(--navy); color: #fff; font-weight: 700; border-radius: 4pt; padding: 3pt 7pt; font-size: 12pt; }
.project { font-size: 10.5pt; color: #33404f; margin: 4pt 0 8pt; }
.grades { display: flex; gap: 10pt; margin: 8pt 0 4pt; }
.grade { border: 1pt solid var(--line); border-radius: 6pt; padding: 6pt 12pt; min-width: 38mm; }
.grade .label { color: var(--muted); font-size: 8pt; text-transform: uppercase; letter-spacing: .06em; }
.grade .value { font-size: 18pt; font-weight: 700; color: var(--navy); }
.grade.final { border-color: var(--accent); background: #eef4fb; }
.toc ol { padding-left: 0; list-style: none; columns: 2; }
.toc li { padding: 3pt 0; border-bottom: 0.6pt dotted var(--line); }
.toc .n { display: inline-block; width: 22pt; color: var(--accent); font-weight: 700; }
.muted { color: var(--muted); font-size: 8.5pt; }
a { color: inherit; text-decoration: none; }
"""


def md_to_html(md: str) -> str:
    return subprocess.run(
        ["pandoc", "-f", "gfm", "-t", "html"], input=md, capture_output=True, text=True, check=True
    ).stdout


def _style_notes(md: str, student: bool) -> str:
    md = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", md)
    labels = "Summary|Strengths|Weaknesses|Questions asked|Comments and recommendations|Topics to study"
    md = re.sub(rf"^\*\*({labels})\*\*\s*$", r"#### \1", md, flags=re.M)
    md = re.sub(rf"^\*\*({labels})\*\*\s*(.+)$", r"#### \1\n\n\2", md, flags=re.M)
    md = re.sub(r"^\*(To think about|Next steps)\*\s*$", r"##### \1", md, flags=re.M)
    heading = "#### Assessment" if student else "#### Assessment (1–5, opinion from the presentation)"
    md = re.sub(r"^\*\*Assessment\*\*.*$", heading, md, flags=re.M)
    if student:
        out = []
        for line in md.splitlines():
            if line.startswith("|"):
                cells = line.strip().strip("|").split("|")
                if len(cells) == 3:
                    line = f"|{cells[0]}|{cells[2]}|"
            out.append(line)
        md = "\n".join(out)
    return md


def _grade_card(label: str, value: str, final: bool = False) -> str:
    shown = f"{value}/20" if value.isdigit() else value
    cls = "grade final" if final else "grade"
    return f'<div class="{cls}"><div class="label">{html.escape(label)}</div><div class="value">{html.escape(shown)}</div></div>'


def group_html(g: Group, student: bool) -> str:
    members = "\n".join(f"| {n} | {num} |" for n, num in g.members)
    comp_md = f"### Components\n\n| Name | Student number |\n| --- | --- |\n{members}\n"
    note = f"> {g.note}\n\n" if g.note else ""
    if student:
        cards = _grade_card("Final grade (0–20)", g.professor_grade, final=True)
    else:
        cards = _grade_card("AI grade", g.ai_grade) + _grade_card("Professor grade", g.professor_grade, final=True)
    return (
        f'<section class="page" id="g{g.number}">'
        f'<div class="group-head"><span class="num">{g.number}</span><h2>{html.escape(g.name)}</h2></div>'
        f'<p class="project"><strong>Project:</strong> {html.escape(g.project)}</p>'
        f"{md_to_html(note + comp_md)}"
        f'<h3>Grade</h3><div class="grades">{cards}</div>'
        f"<h3>Feedback</h3>{md_to_html(_style_notes(g.notes_md, student))}"
        "</section>"
    )


def doc_head(right: str) -> str:
    return (
        f'<div class="doc-head"><span><strong>{COURSE}</strong> · Professors: {PROFESSORS}</span>'
        f"<span>{html.escape(right)}</span></div>"
    )


def general_html(general: str) -> str:
    return f'<section class="page"><h3>General feedback (all groups)</h3>{md_to_html(general)}</section>'


def summary_html(rows: list[list[str]], note: str) -> str:
    body, shade, last = [], False, None
    for r in rows:
        if r[0] != last:
            shade, last = not shade, r[0]
        bg = ' style="background:#eef3f9"' if shade else ""
        cells = "".join(f"<td{bg}>{html.escape(c.replace('*', ''))}</td>" for c in r)
        body.append(f"<tr>{cells}</tr>")
    head = "".join(f"<th>{h}</th>" for h in ["Group", "Component", "Student number", "Score", "AI Grade", "Professor Grade"])
    return (
        '<section class="page"><h3>Summary of assessments</h3>'
        f'<p class="muted">{html.escape(note)}</p>'
        f'<table class="summary"><thead><tr>{head}</tr></thead><tbody>{"".join(body)}</tbody></table></section>'
    )


def page(title: str, body: str) -> str:
    return (
        f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(title)}</title>'
        f"<style>{CSS}</style></head><body>{body}</body></html>"
    )


def chrome() -> str:
    for c in CHROME_CANDIDATES:
        if Path(c).exists() or shutil.which(c):
            return c
    raise SystemExit("Google Chrome not found")


def to_pdf(doc: str, out: Path, tmp: Path) -> None:
    src = tmp / (out.stem + ".html")
    src.write_text(doc)
    subprocess.run(
        [
            chrome(), "--headless", "--disable-gpu", "--no-pdf-header-footer",
            f"--user-data-dir={tmp / 'chrome'}", f"--print-to-pdf={out}", src.as_uri(),
        ],
        check=True, capture_output=True,
    )


def main() -> None:
    general, groups, rows, summary_note = parse()
    stamp = _timestamp()
    (OUT / "groups").mkdir(parents=True, exist_ok=True)
    build_xlsx(rows, summary_note, stamp, OUT / "presentation-grades.xlsx")

    toc = "".join(
        f'<li><a href="#g{g.number}"><span class="n">{g.number}</span>{html.escape(g.name)}</a></li>' for g in groups
    )
    cover = (
        '<section class="cover"><div class="kicker">' + COURSE + "</div>"
        f"<h1>{TITLE}</h1>"
        f'<div class="meta"><div><strong>Professors:</strong> {PROFESSORS}</div>'
        f"<div><strong>Groups:</strong> {len(groups)}</div>"
        f"<div><strong>Generated (UTC):</strong> {stamp}</div></div>"
        '<p class="disclaimer">Evaluation of the project presentations. Notes, assessments and AI grades are an '
        "AI-assisted draft based on the presentation transcript; professor grades are final. Written deliverables "
        "are not included.</p></section>"
    )
    combined = (
        cover
        + f'<section class="page">{doc_head(TITLE)}<h3>Groups</h3><div class="toc"><ol>{toc}</ol></div></section>'
        + general_html(general)
        + "".join(group_html(g, student=False) for g in groups)
        + summary_html(rows, summary_note)
    )
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        to_pdf(page(TITLE, combined), OUT / "presentation-evaluations.pdf", tmp)
        for g in groups:
            head = (
                '<section class="cover" style="height:auto;padding:4mm 0 2mm">'
                f'<div class="kicker">{COURSE}</div><h1 style="font-size:22pt;margin:4pt 0 6pt">Project presentation feedback</h1>'
                f'<div class="meta"><div><strong>Professors:</strong> {PROFESSORS}</div>'
                f"<div><strong>Generated (UTC):</strong> {stamp}</div></div></section>"
            )
            body = head + group_html(g, student=True).replace('class="page"', 'class=""', 1) + general_html(general)
            to_pdf(page(f"{g.name}: feedback", body), OUT / "groups" / f"{g.slug}.pdf", tmp)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
