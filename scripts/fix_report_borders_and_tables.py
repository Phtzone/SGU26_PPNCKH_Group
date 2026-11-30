"""Fix two visual issues in report/Bao_cao_HAR_CNN.docx:
1. Keep page border ONLY on Section 0 (outer cover); remove pgBorders from all other sections.
2. Reformat all data tables with full clean grid borders, proportional column widths (15.5 cm total),
   smart alignment (centered numeric/short columns, left-aligned text columns), vertical centering,
   and row cantSplit.
"""
import re
from pathlib import Path

import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
DOCX_PATH = ROOT / "report" / "Bao_cao_HAR_CNN.docx"
FONT_NAME = "Times New Roman"
BLACK = RGBColor(0, 0, 0)
HEADER_BG = "D9E1F2"
TOTAL_WIDTH_CM = 15.5


def is_short_or_numeric(values):
    """Return True if column values are predominantly short codes, numbers, percentages, or stats."""
    non_empty = [v.strip() for v in values if v.strip()]
    if not non_empty:
        return False
    max_len = max(len(v) for v in non_empty)
    if max_len <= 10:
        return True
    num_like = 0
    for v in non_empty:
        if re.match(r"^[\d\s.,%±−\-–—+/×¹²³⁴⁵⁶⁷⁸⁹⁰⁻¹²³⁴⁵⁶⁷⁸⁹⁰s\(\)]+$", v):
            num_like += 1
    return (num_like / len(non_empty)) >= 0.7


def compute_col_widths_cm(headers, rows, total_cm=TOTAL_WIDTH_CM):
    """Compute proportional column widths in cm based on header and cell content length."""
    ncols = len(headers)
    weights = []
    for ci in range(ncols):
        col_vals = [rows[r][ci] for r in range(len(rows))]
        hdr_len = len(headers[ci])
        avg_len = sum(len(v) for v in col_vals) / max(len(col_vals), 1)
        max_len = max([len(v) for v in col_vals] + [hdr_len])
        # Blend average and max length with a sensible floor for readability
        score = max(hdr_len * 0.9, avg_len * 0.75 + max_len * 0.25, 6.0)
        weights.append(score)

    # Normalize to total_cm with minimum column width 1.6 cm
    raw = [total_cm * w / sum(weights) for w in weights]
    min_w = 1.6 if ncols <= 5 else 1.4
    adjusted = [max(w, min_w) for w in raw]
    scale = total_cm / sum(adjusted)
    return [round(w * scale, 2) for w in adjusted]


def fix_table(tbl):
    nrows = len(tbl.rows)
    ncols = len(tbl.columns)
    if nrows <= 1 and ncols <= 1:
        return  # Skip 1x1 logo placeholder box on outer cover

    headers = [c.text.strip().replace("\n", " ") for c in tbl.rows[0].cells]
    rows = [[c.text.strip().replace("\n", " ") for c in r.cells] for r in tbl.rows[1:]]
    col_widths_cm = compute_col_widths_cm(headers, rows, TOTAL_WIDTH_CM)

    # Determine per-column alignment for body cells
    col_aligns = []
    for ci in range(ncols):
        col_vals = [rows[r][ci] for r in range(len(rows))]
        if ci == 0 and not is_short_or_numeric(col_vals):
            col_aligns.append(WD_ALIGN_PARAGRAPH.LEFT)
        elif is_short_or_numeric(col_vals):
            col_aligns.append(WD_ALIGN_PARAGRAPH.CENTER)
        else:
            col_aligns.append(WD_ALIGN_PARAGRAPH.LEFT)

    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False

    tblPr = tbl._tbl.tblPr
    # Full clean grid borders
    for old in tblPr.findall(qn("w:tblBorders")):
        tblPr.remove(old)
    tblPr.append(parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '  <w:top w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        '  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        '  <w:left w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        '  <w:right w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        '  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '  <w:insideV w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        "</w:tblBorders>"
    ))

    # Fixed layout & exact total width in dxa (1 cm = 567 dxa)
    total_dxa = int(round(TOTAL_WIDTH_CM * 567))
    for tag in ("w:tblW", "w:tblLayout"):
        for old in tblPr.findall(qn(tag)):
            tblPr.remove(old)
    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), str(total_dxa))
    tblW.set(qn("w:type"), "dxa")
    tblPr.append(tblW)
    tblLayout = OxmlElement("w:tblLayout")
    tblLayout.set(qn("w:type"), "fixed")
    tblPr.append(tblLayout)

    # Rebuild tblGrid with exact column widths
    old_grid = tbl._tbl.find(qn("w:tblGrid"))
    if old_grid is not None:
        tbl._tbl.remove(old_grid)
    new_grid = OxmlElement("w:tblGrid")
    col_dxas = [int(round(w * 567)) for w in col_widths_cm]
    # Adjust last column to match exact total_dxa
    col_dxas[-1] += total_dxa - sum(col_dxas)
    for dxa in col_dxas:
        gc = OxmlElement("w:gridCol")
        gc.set(qn("w:w"), str(dxa))
        new_grid.append(gc)
    tblPr.addnext(new_grid)

    font_size = 11.0 if ncols >= 6 else 11.5

    for ri, row in enumerate(tbl.rows):
        is_hdr = ri == 0
        trPr = row._tr.get_or_add_trPr()
        if trPr.find(qn("w:cantSplit")) is None:
            trPr.append(OxmlElement("w:cantSplit"))
        if is_hdr and trPr.find(qn("w:tblHeader")) is None:
            trPr.append(OxmlElement("w:tblHeader"))

        for ci, cell in enumerate(row.cells):
            tcPr = cell._tc.get_or_add_tcPr()
            for tag in ("w:tcW", "w:tcMar", "w:vAlign", "w:shd"):
                for old in tcPr.findall(qn(tag)):
                    tcPr.remove(old)
            tcW = OxmlElement("w:tcW")
            tcW.set(qn("w:w"), str(col_dxas[ci]))
            tcW.set(qn("w:type"), "dxa")
            tcPr.append(tcW)
            tcPr.append(parse_xml(
                f'<w:tcMar {nsdecls("w")}>'
                '  <w:top w:w="65" w:type="dxa"/>'
                '  <w:bottom w:w="65" w:type="dxa"/>'
                '  <w:left w:w="85" w:type="dxa"/>'
                '  <w:right w:w="85" w:type="dxa"/>'
                "</w:tcMar>"
            ))
            vAlign = OxmlElement("w:vAlign")
            vAlign.set(qn("w:val"), "center")
            tcPr.append(vAlign)

            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if is_hdr else col_aligns[ci]
            pf = p.paragraph_format
            pf.space_before = Pt(1)
            pf.space_after = Pt(1)
            pf.line_spacing = 1.15
            pf.first_line_indent = Cm(0)
            pf.left_indent = Cm(0)
            pf.right_indent = Cm(0)
            txt = p.text.strip()
            p.text = ""
            r = p.add_run(txt)
            r.font.name = FONT_NAME
            r.font.size = Pt(font_size)
            r.bold = is_hdr
            r.font.color.rgb = BLACK
            rPr = r._r.get_or_add_rPr()
            rFonts = rPr.find(qn("w:rFonts"))
            if rFonts is None:
                rFonts = OxmlElement("w:rFonts")
                rPr.insert(0, rFonts)
            for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
                rFonts.set(qn(attr), FONT_NAME)


def main():
    doc = docx.Document(str(DOCX_PATH))

    # 1. Remove page borders from every section EXCEPT Section 0 (outer cover)
    removed_borders = 0
    for idx, section in enumerate(doc.sections):
        if idx == 0:
            continue
        sectPr = section._sectPr
        for pb in sectPr.findall(qn("w:pgBorders")):
            sectPr.remove(pb)
            removed_borders += 1

    # 2. Fix all data tables
    fixed_tables = 0
    for tbl in doc.tables:
        if len(tbl.rows) > 1 or len(tbl.columns) > 1:
            fix_table(tbl)
            fixed_tables += 1

    doc.save(str(DOCX_PATH))
    print(f"Removed pgBorders from {removed_borders} non-cover sections; fixed {fixed_tables} data tables.")


if __name__ == "__main__":
    main()
