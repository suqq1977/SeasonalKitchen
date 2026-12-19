# -*- coding: utf-8 -*-
"""Convert docs/软件需求说明书.md to a Word document."""
import io
import os

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor

BASE = r"F:\hellohuawei\SeasonalKitchen\docs"
MD = os.path.join(BASE, "软件需求说明书.md")
OUT = os.path.join(BASE, "软件需求说明书.docx")


def set_font(run, size=11.0, bold=False, code=False):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor(0, 0, 0)
    name = "Consolas" if code else "Times New Roman"
    run.font.name = name
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = rPr.makeelement(qn("w:rFonts"), {})
        rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), name)
    rFonts.set(qn("w:hAnsi"), name)
    rFonts.set(qn("w:eastAsia"), "宋体")


doc = Document()
style = doc.styles["Normal"]
style.font.name = "Times New Roman"
style.font.size = Pt(11)
style.element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")

lines = io.open(MD, encoding="utf-8").read().split("\n")
i = 0
in_code = False
code_buf = []
while i < len(lines):
    line = lines[i].rstrip()
    if line.startswith("```"):
        if in_code:
            p = doc.add_paragraph()
            r = p.add_run("\n".join(code_buf))
            set_font(r, 9.5, code=True)
            code_buf = []
            in_code = False
        else:
            in_code = True
        i += 1
        continue
    if in_code:
        code_buf.append(line)
        i += 1
        continue
    if not line.strip():
        i += 1
        continue
    if line.startswith("### "):
        p = doc.add_heading(line[4:], level=3)
        for r in p.runs:
            set_font(r, 12, True)
    elif line.startswith("## "):
        p = doc.add_heading(line[3:], level=2)
        for r in p.runs:
            set_font(r, 14, True)
    elif line.startswith("# "):
        p = doc.add_heading(line[2:], level=1)
        for r in p.runs:
            set_font(r, 18, True)
    elif line.startswith("|"):
        rows = []
        while i < len(lines) and lines[i].strip().startswith("|"):
            raw = lines[i].strip().strip("|")
            cells = [c.strip() for c in raw.split("|")]
            if not all(set(c) <= set("-: ") for c in cells):
                rows.append(cells)
            i += 1
        if rows:
            ncol = max(len(r) for r in rows)
            table = doc.add_table(rows=len(rows), cols=ncol)
            table.style = "Table Grid"
            for ri, row in enumerate(rows):
                for ci in range(ncol):
                    cell = table.rows[ri].cells[ci]
                    cell.text = row[ci] if ci < len(row) else ""
                    for p in cell.paragraphs:
                        for r in p.runs:
                            set_font(r, 9.5, bold=(ri == 0))
        continue
    elif line.startswith("- "):
        p = doc.add_paragraph(style="List Bullet")
        r = p.add_run(line[2:])
        set_font(r)
    else:
        p = doc.add_paragraph()
        r = p.add_run(line)
        set_font(r)
        p.paragraph_format.line_spacing = 1.25
    i += 1

doc.save(OUT)
print("saved", OUT)
