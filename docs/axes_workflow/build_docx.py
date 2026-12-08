# -*- coding: utf-8 -*-
"""Word version of the axis-construction workflow.  python docs/axes_workflow/build_docx.py"""
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

import content as C

HERE = Path(__file__).parent
COL = {"Avalanches": "257DE0", "Synchronization": "F47230", "Chaos": "00B894", "Power": "F2A600"}
GREY = RGBColor(0x66, 0x66, 0x66)


def shade(cell, hex_):
    tc = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hex_)
    tc.append(sh)


def figure(doc, key, width_cm=25.5):
    path, cap = C.FIGS[key]
    doc.add_picture(str(HERE / path), width=Cm(width_cm))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    p = doc.add_paragraph(cap); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in p.runs:
        r.italic = True; r.font.size = Pt(9); r.font.color.rgb = GREY


def bullets(doc, items):
    for t in items:
        doc.add_paragraph(t, style="List Bullet")


def main():
    doc = Document()
    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width, sec.page_height = Cm(29.7), Cm(21.0)
    for m in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, m, Cm(1.8))
    st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(11)

    doc.add_heading(C.TITLE, 0)
    p = doc.add_paragraph(C.SUBTITLE); p.runs[0].font.color.rgb = GREY
    figure(doc, "workflow")
    t = doc.add_table(rows=1, cols=4); t.style = "Table Grid"
    for i, (num, name, txt) in enumerate(C.STEPS):
        c = t.rows[0].cells[i]
        c.paragraphs[0].add_run(f"{num}  {name}").bold = True
        r = c.add_paragraph().add_run(txt); r.font.size = Pt(9.5)

    # ---- I
    h = doc.add_heading("I  Categories and their literature", 1)
    h.paragraph_format.page_break_before = True
    figure(doc, "categories", 18)
    doc.add_paragraph("Frame: " + "; ".join(C.FRAME_REFS) + ". # = number of the reference in O'Byrne & Jerbi 2022, as in Criticality_modelli_e_fasi_brain.docx.").runs[0].font.size = Pt(9.5)
    t = doc.add_table(rows=1, cols=4); t.style = "Table Grid"
    for i, (ax, refs) in enumerate(C.BIBLIO.items()):
        c = t.rows[0].cells[i]
        shade(c, "FFFFFF")
        r = c.paragraphs[0].add_run(ax); r.bold = True; r.font.color.rgb = RGBColor.from_string(COL[ax])
        r = c.add_paragraph().add_run(C.CATEGORY_NOTE[ax]); r.italic = True; r.font.size = Pt(8.5)
        for ref in refs:
            q = c.add_paragraph(style="List Bullet"); rr = q.add_run(ref); rr.font.size = Pt(7.5); q.paragraph_format.space_after = Pt(0)

    # ---- II
    h = doc.add_heading("II  Indexes per axis", 1)
    h.paragraph_format.page_break_before = True
    doc.add_paragraph(C.STEP2_NOTE).runs[0].font.size = Pt(9.5)
    t = doc.add_table(rows=1, cols=4); t.style = "Table Grid"
    for c, h in zip(t.rows[0].cells, ["Index", "Equation (reference)", "Used on EEG / MEG", "⚑"]):
        c.paragraphs[0].add_run(h).bold = True; shade(c, "EFEFEF")
    last = None
    for ax, name, eq, eeg, chk in C.INDEXES:
        if ax != last:
            row = t.add_row(); m = row.cells[0].merge(row.cells[3])
            r = m.paragraphs[0].add_run(ax); r.bold = True; r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            shade(m, COL[ax]); last = ax
        row = t.add_row().cells
        for c, v in zip(row, [name, eq, eeg, "⚑" if chk else ""]):
            r = c.paragraphs[0].add_run(v); r.font.size = Pt(8.5)
            c.paragraphs[0].paragraph_format.space_after = Pt(0)
    t.autofit = False
    for row in t.rows:
        for c, w in zip(row.cells, [7, 8.5, 9.6, 1]):
            c.width = Cm(w)

    # ---- III
    h = doc.add_heading("III  Remove redundant indexes", 1)
    h.paragraph_format.page_break_before = True
    bullets(doc, C.STEP3_TEXT)
    figure(doc, "correlation", 19)

    # ---- IV
    h = doc.add_heading("IV  First principal component = axis", 1)
    h.paragraph_format.page_break_before = True
    bullets(doc, C.STEP4_TEXT)
    figure(doc, "pca")

    out = HERE / "Axes_construction_workflow.docx"
    doc.save(out)
    print(out)


if __name__ == "__main__":
    main()
