"""Generate a LaTeX-style Word (.docx) report matching report/latex/main.pdf.

Reads report/PPNCKH_HAR_CNN.docx (never overwriting it) and writes
report/Bao_cao_HAR_CNN_LaTeX_Style.docx with:
- Single clean cover page (black double border, SGU logo, course name, title,
  ThS. Truong Hoang Huy, 5-member booktabs table, Dec 2026) — no page number.
- Frontmatter starting at Roman numeral `i`: Loi cam doan, Cam ta, Tom tat,
  Muc luc, Danh sach cac chu viet tat (12 ABC entries, booktabs), Danh sach
  cac bang, Danh sach cac hinh.
- Main body starting at Arabic `1`: 12pt Times New Roman, centered 2-line
  chapter/appendix titles (CHUONG X / TEN CHUONG), dotted section numbers
  (1.1.), pure B&W booktabs tables (top/mid/bottom rules only, no vertical
  lines, no blue shading), bold-colon captions (Bang 1.1: / Hinh 2.1:),
  no running header, centered page number footer.
"""
from __future__ import annotations

import re
from pathlib import Path

import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
SRC_DOCX = ROOT / "report" / "PPNCKH_HAR_CNN.docx"
OUT_DOCX = ROOT / "report" / "Bao_cao_HAR_CNN_LaTeX_Style.docx"
LOGO_PATH = ROOT / "report" / "latex" / "figures" / "logo_sgu.jpg"

FONT_NAME = "Times New Roman"
BLACK = RGBColor(0, 0, 0)

MEMBERS = [
    ("Phạm Hoàng Tiến", "3123580051"),
    ("Thạch Ngọc Thảo", "3123580046"),
    ("Nguyễn Thái Tú", "3123580058"),
    ("Biện Hữu Khang", "3123580017"),
    ("Trần Nguyễn Minh Tiến", "3123580052"),
]

ABBREVIATIONS = [
    ("CNN", "Convolutional Neural Network – Mạng nơ-ron tích chập"),
    ("ECE", "Expected Calibration Error – Sai số hiệu chỉnh kỳ vọng"),
    ("GAP", "Global Average Pooling – Lấy trung bình toàn cục"),
    ("HAR", "Human Activity Recognition – Nhận dạng hoạt động con người"),
    ("IMU", "Inertial Measurement Unit – Cảm biến đo lường quán tính"),
    ("PCA", "Principal Component Analysis – Phân tích thành phần chính"),
    ("RF", "Random Forest – Rừng ngẫu nhiên"),
    ("SD", "Standard Deviation – Độ lệch chuẩn mẫu"),
    ("SGD", "Stochastic Gradient Descent – Hạ gradient ngẫu nhiên"),
    ("SHA-256", "Secure Hash Algorithm 256-bit – Hàm băm mật mã kiểm tra toàn vẹn"),
    ("SVM", "Support Vector Machine – Máy vectơ hỗ trợ"),
    ("t-SNE", "t-Distributed Stochastic Neighbor Embedding – Nhúng láng giềng ngẫu nhiên phân bố t"),
]


def set_run_font(run, size_pt=12.0, bold=None, italic=None, color=BLACK, font_name=FONT_NAME):
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    run.font.color.rgb = color
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), font_name)


def remove_element(el):
    parent = el.getparent()
    if parent is not None:
        parent.remove(el)


def clear_shading(el):
    for shd in list(el.findall(qn("w:shd"))):
        el.remove(shd)


def configure_a4(section, left_cm=3.5, right_cm=2.0, top_cm=2.5, bottom_cm=2.5):
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.left_margin = Cm(left_cm)
    section.right_margin = Cm(right_cm)
    section.top_margin = Cm(top_cm)
    section.bottom_margin = Cm(bottom_cm)
    section.header_distance = Cm(1.25)
    section.footer_distance = Cm(1.25)


def set_black_double_border(section):
    sectPr = section._sectPr
    for old in list(sectPr.findall(qn("w:pgBorders"))):
        sectPr.remove(old)
    pgBorders = parse_xml(
        f'<w:pgBorders {nsdecls("w")} w:offsetFrom="page">'
        '  <w:top w:val="double" w:sz="10" w:space="24" w:color="000000"/>'
        '  <w:left w:val="double" w:sz="10" w:space="24" w:color="000000"/>'
        '  <w:bottom w:val="double" w:sz="10" w:space="24" w:color="000000"/>'
        '  <w:right w:val="double" w:sz="10" w:space="24" w:color="000000"/>'
        "</w:pgBorders>"
    )
    sectPr.append(pgBorders)


def remove_page_borders(section):
    sectPr = section._sectPr
    for old in list(sectPr.findall(qn("w:pgBorders"))):
        sectPr.remove(old)


def set_page_number_format(section, fmt="decimal", start=1):
    sectPr = section._sectPr
    for old in list(sectPr.findall(qn("w:pgNumType"))):
        sectPr.remove(old)
    pgNumType = OxmlElement("w:pgNumType")
    pgNumType.set(qn("w:fmt"), fmt)
    pgNumType.set(qn("w:start"), str(start))
    sectPr.append(pgNumType)


def set_clean_footer_page_number(section):
    section.header.is_linked_to_previous = False
    section.footer.is_linked_to_previous = False
    for hp in section.header.paragraphs:
        hp.text = ""
    fp = section.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fp.text = ""
    run = fp.add_run()
    set_run_font(run, size_pt=11.5, bold=False, italic=False)
    for xml_s in (
        f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>',
        f'<w:instrText {nsdecls("w")} xml:space="preserve"> PAGE </w:instrText>',
        f'<w:fldChar {nsdecls("w")} w:fldCharType="separate"/>',
        f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>',
    ):
        run._r.append(parse_xml(xml_s))


def clear_header_footer(section):
    section.header.is_linked_to_previous = False
    section.footer.is_linked_to_previous = False
    for p in section.header.paragraphs:
        p.text = ""
    for p in section.footer.paragraphs:
        p.text = ""


def style_table_booktabs(table, font_size=10.5, bold_first_col=False, center_cols=None):
    """Style a Word table in pure B&W LaTeX booktabs style (top, mid, bottom rules only)."""
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    tblPr = table._tbl.tblPr
    for old in list(tblPr.findall(qn("w:tblBorders"))):
        tblPr.remove(old)
    tblPr.append(parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '  <w:top w:val="single" w:sz="12" w:space="0" w:color="000000"/>'
        '  <w:bottom w:val="single" w:sz="12" w:space="0" w:color="000000"/>'
        '  <w:left w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '  <w:right w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '  <w:insideH w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        '  <w:insideV w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        "</w:tblBorders>"
    ))

    for ri, row in enumerate(table.rows):
        is_hdr = ri == 0
        trPr = row._tr.get_or_add_trPr()
        if trPr.find(qn("w:cantSplit")) is None:
            trPr.append(OxmlElement("w:cantSplit"))
        if is_hdr and trPr.find(qn("w:tblHeader")) is None:
            trPr.append(OxmlElement("w:tblHeader"))

        for ci, cell in enumerate(row.cells):
            tcPr = cell._tc.get_or_add_tcPr()
            clear_shading(tcPr)
            for old_b in list(tcPr.findall(qn("w:tcBorders"))):
                tcPr.remove(old_b)
            if is_hdr:
                tcPr.append(parse_xml(
                    f'<w:tcBorders {nsdecls("w")}>'
                    '  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
                    "</w:tcBorders>"
                ))
            for old_m in list(tcPr.findall(qn("w:tcMar"))):
                tcPr.remove(old_m)
            tcPr.append(parse_xml(
                f'<w:tcMar {nsdecls("w")}>'
                '  <w:top w:w="65" w:type="dxa"/>'
                '  <w:bottom w:w="65" w:type="dxa"/>'
                '  <w:left w:w="90" w:type="dxa"/>'
                '  <w:right w:w="90" w:type="dxa"/>'
                "</w:tcMar>"
            ))
            for old_v in list(tcPr.findall(qn("w:vAlign"))):
                tcPr.remove(old_v)
            vA = OxmlElement("w:vAlign")
            vA.set(qn("w:val"), "center")
            tcPr.append(vA)

            for p in cell.paragraphs:
                pf = p.paragraph_format
                pf.space_before = Pt(1)
                pf.space_after = Pt(1)
                pf.line_spacing = 1.15
                pf.first_line_indent = Cm(0)
                if center_cols is not None and ci in center_cols:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                elif is_hdr:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if (center_cols is None and ci > 0) else p.alignment
                for r in p.runs:
                    set_run_font(
                        r,
                        size_pt=font_size,
                        bold=True if (is_hdr or (bold_first_col and ci == 0)) else r.bold,
                    )


def make_p_before(doc, anchor_el, text="", size=12.0, bold=False, italic=False,
                  align=WD_ALIGN_PARAGRAPH.CENTER, sb=0, sa=4, ls=1.25):
    p = doc.add_paragraph()
    anchor_el.addprevious(p._p)
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(sb)
    pf.space_after = Pt(sa)
    pf.line_spacing = ls
    pf.first_line_indent = Cm(0)
    if text:
        r = p.add_run(text)
        set_run_font(r, size_pt=size, bold=bold, italic=italic)
    return p


def rebuild_cover_and_remove_inner_cover(doc):
    """Replace outer+inner cover (Sections 0 & 1) with a single LaTeX/CreditSeg-style cover."""
    body = doc.element.body

    # Locate the paragraph "LỜI CAM ĐOAN" (start of frontmatter Section 2)
    loi_cam_doan_p = None
    for p in doc.paragraphs:
        if p.text.strip().upper() == "LỜI CAM ĐOAN":
            loi_cam_doan_p = p._p
            break
    if loi_cam_doan_p is None:
        raise RuntimeError("Could not find 'LỜI CAM ĐOAN' landmark")

    # Find the section-break paragraph right before LỜI CAM ĐOAN (it separates cover from frontmatter)
    # Remove all body children before loi_cam_doan_p, keeping one clean section-break paragraph at the end of cover.
    children = list(body)
    idx_loi = children.index(loi_cam_doan_p)

    # Extract the sectPr of the cover section (first section break) to preserve clean cover section break
    cover_sectPr = None
    for el in children[:idx_loi]:
        pPr = el.find(qn("w:pPr"))
        if pPr is not None and pPr.find(qn("w:sectPr")) is not None:
            cover_sectPr = pPr.find(qn("w:sectPr"))
            break

    # Remove everything before LỜI CAM ĐOAN
    for el in children[:idx_loi]:
        body.remove(el)

    # Build clean single cover page right before loi_cam_doan_p
    make_p_before(doc, loi_cam_doan_p, "UBND TP. HỒ CHÍ MINH", size=12, bold=True, sb=6, sa=2, ls=1.15)
    make_p_before(doc, loi_cam_doan_p, "TRƯỜNG ĐẠI HỌC SÀI GÒN", size=13, bold=True, sb=0, sa=2, ls=1.15)
    make_p_before(doc, loi_cam_doan_p, "KHOA TOÁN – ỨNG DỤNG", size=12, bold=True, sb=0, sa=18, ls=1.15)

    # Insert SGU Logo
    p_logo = make_p_before(doc, loi_cam_doan_p, "", sb=4, sa=18, ls=1.0)
    p_logo.add_run().add_picture(str(LOGO_PATH), width=Cm(3.9))

    make_p_before(
        doc, loi_cam_doan_p,
        "HỌC PHẦN: PHƯƠNG PHÁP NGHIÊN CỨU KHOA HỌC\nTRONG KHOA HỌC DỮ LIỆU",
        size=12.5, bold=True, sb=4, sa=14, ls=1.25,
    )
    make_p_before(doc, loi_cam_doan_p, "Đề tài:", size=12, bold=False, sb=0, sa=8, ls=1.15)
    make_p_before(
        doc, loi_cam_doan_p,
        "NGHIÊN CỨU VÀ TÁI HIỆN MỘT PHẦN MÔ HÌNH\n"
        "MẠNG NƠ-RON TÍCH CHẬP TRONG NHẬN DẠNG HOẠT ĐỘNG\n"
        "CON NGƯỜI TỪ CẢM BIẾN ĐIỆN THOẠI THÔNG MINH",
        size=14, bold=True, sb=0, sa=22, ls=1.35,
    )
    make_p_before(
        doc, loi_cam_doan_p,
        "GIẢNG VIÊN HƯỚNG DẪN: THS. TRƯƠNG HOÀNG HUY",
        size=12, bold=True, sb=0, sa=20, ls=1.15,
    )
    make_p_before(doc, loi_cam_doan_p, "Thành viên thực hiện", size=11.5, bold=True, sb=0, sa=6, ls=1.15)

    # Create booktabs 5-member table and move it before loi_cam_doan_p
    tbl = doc.add_table(rows=1 + len(MEMBERS), cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    col_widths_cm = [7.6, 3.6]
    col_dxas = [int(round(w * 567)) for w in col_widths_cm]

    tblPr = tbl._tbl.tblPr
    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), str(sum(col_dxas)))
    tblW.set(qn("w:type"), "dxa")
    tblPr.append(tblW)
    tblLayout = OxmlElement("w:tblLayout")
    tblLayout.set(qn("w:type"), "fixed")
    tblPr.append(tblLayout)

    grid = tbl._tbl.find(qn("w:tblGrid"))
    if grid is not None:
        tbl._tbl.remove(grid)
    new_grid = OxmlElement("w:tblGrid")
    for dxa in col_dxas:
        gc = OxmlElement("w:gridCol")
        gc.set(qn("w:w"), str(dxa))
        new_grid.append(gc)
    tblPr.addnext(new_grid)

    rows_data = [("Họ và tên", "MSSV")] + MEMBERS
    for ri, (name, mssv) in enumerate(rows_data):
        for ci, val in enumerate((name, mssv)):
            cell = tbl.rows[ri].cells[ci]
            tcPr = cell._tc.get_or_add_tcPr()
            tcW = OxmlElement("w:tcW")
            tcW.set(qn("w:w"), str(col_dxas[ci]))
            tcW.set(qn("w:type"), "dxa")
            tcPr.append(tcW)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if ci == 1 else WD_ALIGN_PARAGRAPH.LEFT
            p.text = ""
            r = p.add_run(val)
            set_run_font(r, size_pt=11.5, bold=(ri == 0))

    style_table_booktabs(tbl, font_size=11.5, bold_first_col=False, center_cols={1})
    loi_cam_doan_p.addprevious(tbl._tbl)

    # Bottom date + fresh nextPage section break (avoids oddPage blank page)
    p_date = make_p_before(
        doc, loi_cam_doan_p,
        "Thành phố Hồ Chí Minh, tháng 12 năm 2026",
        size=11.5, bold=True, sb=16, sa=0, ls=1.15,
    )
    pPr = p_date._p.get_or_add_pPr()
    sectPr = parse_xml(f'<w:sectPr {nsdecls("w")}><w:type w:val="nextPage"/></w:sectPr>')
    pPr.append(sectPr)


def update_frontmatter(doc):
    """Update Lời cam đoan, Cảm tạ, Mục lục, Danh sách chữ viết tắt to match LaTeX main.pdf."""
    # 1. Update Lời cam đoan & Cảm tạ text to include ThS. Trương Hoàng Huy + align signature
    for p in doc.paragraphs:
        t = p.text.strip()
        if t.startswith("Nhóm chúng tôi xin cam đoan"):
            p.text = ""
            r = p.add_run(
                "Nhóm chúng tôi xin cam đoan đây là công trình nghiên cứu khoa học do nhóm trực tiếp "
                "thực hiện dưới sự hướng dẫn của ThS. Trương Hoàng Huy trong học phần Phương pháp "
                "nghiên cứu khoa học trong Khoa học dữ liệu."
            )
            set_run_font(r, size_pt=12)
        elif t.startswith("Để hoàn thành báo cáo nghiên cứu khoa học này"):
            p.text = ""
            r = p.add_run(
                "Để hoàn thành báo cáo nghiên cứu khoa học này, nhóm chúng tôi xin bày tỏ lòng biết ơn "
                "chân thành đến ThS. Trương Hoàng Huy – giảng viên hướng dẫn môn Phương pháp nghiên cứu "
                "khoa học trong Khoa học dữ liệu – đã tận tình truyền đạt kiến thức về thiết kế thực nghiệm, "
                "tư duy phản biện khoa học và phương pháp trình bày học thuật."
            )
            set_run_font(r, size_pt=12)
        elif t == "Xin trân trọng cảm ơn!":
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.space_before = Pt(12)
            for r in p.runs:
                set_run_font(r, size_pt=12, italic=False)
        elif t in ("Thành phố Hồ Chí Minh, ngày ... tháng 12 năm 2026", "Đại diện nhóm thực hiện", "(Ký tên và ghi rõ họ và tên)"):
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.left_indent = Cm(6.2)
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.space_before = Pt(24 if "Thành phố" in t else 4)
            p.paragraph_format.space_after = Pt(4)
            for r in p.runs:
                set_run_font(r, size_pt=12, bold=("Đại diện" in t), italic=("Đại diện" not in t))

    # 2. Clean MỤC LỤC: remove TRANG, Trang tựa, Trang bìa trong; adjust Roman pages
    to_remove = []
    in_toc = False
    for p in doc.paragraphs:
        t = p.text.strip()
        if t == "MỤC LỤC":
            in_toc = True
            continue
        if t == "DANH SÁCH CÁC CHỮ VIẾT TẮT":
            in_toc = False
            continue
        if in_toc:
            if t == "TRANG" or t.startswith("Trang tựa") or t.startswith("Trang bìa trong"):
                to_remove.append(p._p)
                continue
            # Ensure clean black 11.5pt font in TOC
            p.paragraph_format.space_before = Pt(2 if t.startswith(("CHƯƠNG", "TÀI LIỆU", "PHỤ LỤC", "Lời", "Cảm", "Tóm", "Mục", "Danh")) else 0.5)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.2
            p.paragraph_format.first_line_indent = Cm(0)
            is_major = t.startswith(("CHƯƠNG", "TÀI LIỆU", "PHỤ LỤC", "Lời", "Cảm", "Tóm", "Mục", "Danh"))
            # Replace right-tab leader: no dots for major lines, dotted for subsections (like LaTeX!)
            p.paragraph_format.tab_stops.clear_all()
            p.paragraph_format.tab_stops.add_tab_stop(
                Cm(15.5),
                WD_TAB_ALIGNMENT.RIGHT,
                WD_TAB_LEADER.SPACES if is_major else WD_TAB_LEADER.DOTS,
            )
            for r in p.runs:
                set_run_font(r, size_pt=11.5, bold=is_major, italic=False)
        elif t.startswith(("BẢNG\t", "HÌNH\t")):
            to_remove.append(p._p)
    for el in to_remove:
        remove_element(el)

    # 3. Rebuild DANH SÁCH CÁC CHỮ VIẾT TẮT table with all 12 sorted entries (matching LaTeX)
    # Table 0 is now the Cover table; Table 1 is the Abbreviations table.
    if len(doc.tables) >= 2:
        abbr_tbl = doc.tables[1]
        # Resize rows to 1 + len(ABBREVIATIONS)
        while len(abbr_tbl.rows) < 1 + len(ABBREVIATIONS):
            abbr_tbl.add_row()
        while len(abbr_tbl.rows) > 1 + len(ABBREVIATIONS):
            remove_element(abbr_tbl.rows[-1]._tr)

        rows_data = [("Chữ viết tắt", "Giải nghĩa")] + ABBREVIATIONS
        col_widths_cm = [3.4, 12.1]
        col_dxas = [int(round(w * 567)) for w in col_widths_cm]
        for ri, (k, v) in enumerate(rows_data):
            for ci, val in enumerate((k, v)):
                cell = abbr_tbl.rows[ri].cells[ci]
                tcPr = cell._tc.get_or_add_tcPr()
                for old_w in list(tcPr.findall(qn("w:tcW"))):
                    tcPr.remove(old_w)
                tcW = OxmlElement("w:tcW")
                tcW.set(qn("w:w"), str(col_dxas[ci]))
                tcW.set(qn("w:type"), "dxa")
                tcPr.append(tcW)
                p = cell.paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.text = ""
                r = p.add_run(val)
                set_run_font(r, size_pt=11.5, bold=(ri == 0 or ci == 0))
        style_table_booktabs(abbr_tbl, font_size=11.5, bold_first_col=True, center_cols=set())


def format_body_and_tables(doc):
    """Apply LaTeX-equivalent typography to all headings, body paragraphs, captions, and tables."""
    front_titles = {
        "LỜI CAM ĐOAN", "CẢM TẠ", "TÓM TẮT", "MỤC LỤC",
        "DANH SÁCH CÁC CHỮ VIẾT TẮT", "DANH SÁCH CÁC BẢNG", "DANH SÁCH CÁC HÌNH",
    }
    in_frontmatter_list = False
    for p in doc.paragraphs:
        t = p.text.strip()
        if not t:
            continue

        # Frontmatter titles (centered 14pt bold)
        if t.upper() in front_titles:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(14)
            p.paragraph_format.line_spacing = 1.2
            if t.upper() == "LỜI CAM ĐOAN":
                p.paragraph_format.page_break_before = False
            for r in p.runs:
                set_run_font(r, size_pt=14, bold=True, italic=False)
            in_frontmatter_list = t.upper() in ("MỤC LỤC", "DANH SÁCH CÁC BẢNG", "DANH SÁCH CÁC HÌNH")
            continue

        if p.style.name == "Heading 1":
            in_frontmatter_list = False
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(16)
            p.paragraph_format.line_spacing = 1.35
            p.paragraph_format.keep_with_next = True
            # Split "CHƯƠNG X. TITLE" or "PHỤ LỤC A. TITLE" into 2 centered lines (LaTeX display style!)
            m = re.match(r"^(CHƯƠNG\s+\d+|PHỤ LỤC\s+[A-Z])\.\s*(.+)$", t, flags=re.IGNORECASE)
            if m:
                line1 = m.group(1).upper()
                line2 = m.group(2).upper()
                p.text = ""
                r1 = p.add_run(line1 + "\n" + line2)
                set_run_font(r1, size_pt=14, bold=True, italic=False)
            else:
                p.text = ""
                r1 = p.add_run(t.upper())
                set_run_font(r1, size_pt=14, bold=True, italic=False)
            continue

        if p.style.name == "Heading 2":
            in_frontmatter_list = False
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(5)
            p.paragraph_format.line_spacing = 1.25
            p.paragraph_format.keep_with_next = True
            # Add trailing dot to section numbers: "1.1 Title" -> "1.1. Title" (matching LaTeX!)
            m = re.match(r"^(\d+\.\d+)\s+(.+)$", t)
            if m:
                new_t = f"{m.group(1)}. {m.group(2)}"
                p.text = ""
                r = p.add_run(new_t)
                set_run_font(r, size_pt=13, bold=True, italic=False)
            else:
                for r in p.runs:
                    set_run_font(r, size_pt=13, bold=True, italic=False)
            continue

        # Skip TOC / LOT / LOF lines already formatted or format LOT/LOF cleanly
        if in_frontmatter_list:
            if "\t" in p.text:
                p.paragraph_format.space_before = Pt(1)
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.line_spacing = 1.2
                p.paragraph_format.first_line_indent = Cm(0)
                for r in p.runs:
                    set_run_font(r, size_pt=11.5)
            continue

        # Table captions: "Bảng X.Y. ..." -> bold "Bảng X.Y:" + regular desc (centered, 10.5pt)
        m_tab = re.match(r"^(Bảng\s+(?:\d+\.\d+|[A-Z]\.\d+))[\.:]\s*(.+)$", t)
        if m_tab and "\t" not in t:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.line_spacing = 1.2
            p.paragraph_format.keep_with_next = True
            p.text = ""
            r_lbl = p.add_run(f"{m_tab.group(1)}: ")
            set_run_font(r_lbl, size_pt=10.5, bold=True, italic=False)
            r_txt = p.add_run(m_tab.group(2))
            set_run_font(r_txt, size_pt=10.5, bold=False, italic=False)
            continue

        # Figure captions: "Hình X.Y. ..." -> bold "Hình X.Y:" + regular desc (centered, 10.5pt)
        m_fig = re.match(r"^(Hình\s+(?:\d+\.\d+|[A-Z]\.\d+))[\.:]\s*(.+)$", t)
        if m_fig and "\t" not in t:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(10)
            p.paragraph_format.line_spacing = 1.2
            p.text = ""
            r_lbl = p.add_run(f"{m_fig.group(1)}: ")
            set_run_font(r_lbl, size_pt=10.5, bold=True, italic=False)
            r_txt = p.add_run(m_fig.group(2))
            set_run_font(r_txt, size_pt=10.5, bold=False, italic=False)
            continue

        # Source lines below tables
        if t.startswith("Nguồn dữ liệu"):
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(8)
            p.paragraph_format.line_spacing = 1.15
            for r in p.runs:
                set_run_font(r, size_pt=9.5, bold=False, italic=True)
            continue

        # Sub-headings (bold-italic standalone lines in body)
        if all(r.bold and r.italic for r in p.runs if r.text.strip()) and len(t) < 120:
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            for r in p.runs:
                set_run_font(r, size_pt=12, bold=True, italic=True)
            continue

        # Standard body paragraphs (skip cover paragraphs which are centered)
        if p.alignment in (WD_ALIGN_PARAGRAPH.JUSTIFY, WD_ALIGN_PARAGRAPH.LEFT, None):
            # Do not mess with cover or signature lines already set
            if p.paragraph_format.left_indent and p.paragraph_format.left_indent >= Cm(5):
                continue
            p.paragraph_format.line_spacing = 1.38
            p.paragraph_format.space_after = Pt(5)
            if p.alignment != WD_ALIGN_PARAGRAPH.LEFT and not t.startswith(("Từ khóa:", "[")):
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.first_line_indent = Cm(1.0)
            for r in p.runs:
                set_run_font(r, size_pt=12)

    # Style all body tables (index >= 2: 0=cover, 1=abbreviations, 2..=body tables)
    for tbl in doc.tables[2:]:
        style_table_booktabs(tbl, font_size=10.5, bold_first_col=False)


def configure_sections(doc):
    """Configure 3 clean sections: 0=Cover (no page num), 1=Frontmatter (roman i), 2=Body (arabic 1)."""
    if len(doc.sections) != 3:
        print(f"Warning: expected 3 sections, got {len(doc.sections)}")
    # Section 0: Cover
    s0 = doc.sections[0]
    configure_a4(s0, left_cm=2.5, right_cm=2.5, top_cm=2.2, bottom_cm=2.2)
    set_black_double_border(s0)
    clear_header_footer(s0)

    # Section 1: Frontmatter (Roman starting at i)
    if len(doc.sections) >= 2:
        s1 = doc.sections[1]
        configure_a4(s1, left_cm=3.5, right_cm=2.0, top_cm=2.5, bottom_cm=2.5)
        remove_page_borders(s1)
        set_page_number_format(s1, fmt="lowerRoman", start=1)
        set_clean_footer_page_number(s1)

    # Section 2: Main Body (Arabic starting at 1)
    if len(doc.sections) >= 3:
        s2 = doc.sections[2]
        configure_a4(s2, left_cm=3.5, right_cm=2.0, top_cm=2.5, bottom_cm=2.5)
        remove_page_borders(s2)
        set_page_number_format(s2, fmt="decimal", start=1)
        set_clean_footer_page_number(s2)


def main():
    doc = docx.Document(str(SRC_DOCX))
    rebuild_cover_and_remove_inner_cover(doc)
    update_frontmatter(doc)
    format_body_and_tables(doc)
    configure_sections(doc)
    doc.save(str(OUT_DOCX))
    print(f"Saved LaTeX-style Word report to {OUT_DOCX}")
    print(f"Sections: {len(doc.sections)}, Paragraphs: {len(doc.paragraphs)}, Tables: {len(doc.tables)}")


if __name__ == "__main__":
    main()
