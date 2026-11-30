"""Reformat report/Bao_cao_HAR_CNN.docx to the Vietnamese university thesis standard (Phụ lục 1-11).

- Font: Times New Roman throughout (body 13pt, 1.5 line spacing, justified)
- Page setup: A4, margins Left 3.5cm, Right 2.0cm, Top 2.5cm, Bottom 2.5cm
- Section 1: Outer Cover (Phụ lục 1, double border) + Inner Cover (Phụ lục 2) — no page numbers
- Section 2: Front matter with lowercase Roman page numbers starting at iii:
    LỜI CAM ĐOAN, CẢM TẠ, TÓM TẮT (<=1 page), MỤC LỤC,
    DANH SÁCH CÁC CHỮ VIẾT TẮT, DANH SÁCH CÁC BẢNG, DANH SÁCH CÁC HÌNH
- Section 3: Main chapters (Chương 1-6), TÀI LIỆU THAM KHẢO (Phụ lục 11 ABC style), PHỤ LỤC A
    with Arabic page numbers starting at 1.
"""
import io
import re
from copy import deepcopy
from pathlib import Path

import docx
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
SRC_DOCX = ROOT / "report" / "Bao_cao_HAR_CNN.docx"
OUT_DOCX = ROOT / "report" / "Bao_cao_HAR_CNN.docx"
BACKUP_DOCX = ROOT / "report" / "Bao_cao_HAR_CNN_backup_pre_format.docx"

FONT_NAME = "Times New Roman"
BLACK = RGBColor(0, 0, 0)
HEADER_BG = "D9E1F2"


def set_run_font(run, size_pt=13, bold=False, italic=False, color=BLACK):
    run.font.name = FONT_NAME
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = color
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), FONT_NAME)


def configure_section_a4(section, left_cm=3.5, right_cm=2.0, top_cm=2.5, bottom_cm=2.5):
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.left_margin = Cm(left_cm)
    section.right_margin = Cm(right_cm)
    section.top_margin = Cm(top_cm)
    section.bottom_margin = Cm(bottom_cm)
    section.header_distance = Cm(1.25)
    section.footer_distance = Cm(1.25)


def add_page_border(section):
    """Add classic Vietnamese thesis double-line border around the outer cover page."""
    sectPr = section._sectPr
    pgBorders = parse_xml(
        f'<w:pgBorders {nsdecls("w")} w:offsetFrom="page">'
        '  <w:top w:val="double" w:sz="12" w:space="24" w:color="1F4E79"/>'
        '  <w:left w:val="double" w:sz="12" w:space="24" w:color="1F4E79"/>'
        '  <w:bottom w:val="double" w:sz="12" w:space="24" w:color="1F4E79"/>'
        '  <w:right w:val="double" w:sz="12" w:space="24" w:color="1F4E79"/>'
        "</w:pgBorders>"
    )
    sectPr.append(pgBorders)


def set_page_number_format(section, fmt="decimal", start=1):
    """Set section page numbering format ('decimal' or 'lowerRoman') and starting number."""
    sectPr = section._sectPr
    for old in sectPr.findall(qn("w:pgNumType")):
        sectPr.remove(old)
    pgNumType = OxmlElement("w:pgNumType")
    pgNumType.set(qn("w:fmt"), fmt)
    pgNumType.set(qn("w:start"), str(start))
    sectPr.append(pgNumType)


def add_centered_page_number_footer(section):
    section.footer.is_linked_to_previous = False
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.text = ""
    run = p.add_run()
    set_run_font(run, size_pt=12)
    fld1 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>')
    instr = parse_xml(f'<w:instrText {nsdecls("w")} xml:space="preserve"> PAGE </w:instrText>')
    fld2 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="separate"/>')
    fld3 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>')
    run._r.append(fld1)
    run._r.append(instr)
    run._r.append(fld2)
    run._r.append(fld3)


def clear_header_footer(section):
    section.header.is_linked_to_previous = False
    section.footer.is_linked_to_previous = False
    section.header.paragraphs[0].text = ""
    section.footer.paragraphs[0].text = ""


def add_p(doc, text="", size=13, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
          space_before=0, space_after=6, line_spacing=1.5, first_line_cm=0.0, left_indent_cm=0.0,
          page_break_before=False, keep_with_next=False, style=None):
    p = doc.add_paragraph(style=style) if style else doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.line_spacing = line_spacing
    if first_line_cm:
        pf.first_line_indent = Cm(first_line_cm)
    if left_indent_cm:
        pf.left_indent = Cm(left_indent_cm)
    pf.page_break_before = page_break_before
    pf.keep_with_next = keep_with_next
    if text:
        run = p.add_run(text)
        set_run_font(run, size_pt=size, bold=bold, italic=italic)
    return p


def add_toc_line(doc, label, page_str, bold=False, indent_cm=0.0, size=13):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.space_before = Pt(2)
    pf.space_after = Pt(3)
    pf.line_spacing = 1.3
    if indent_cm:
        pf.left_indent = Cm(indent_cm)
    # Right tab stop at 15.5 cm (21.0 - 3.5 - 2.0)
    pf.tab_stops.add_tab_stop(Cm(15.5), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    r1 = p.add_run(f"{label}\t{page_str}")
    set_run_font(r1, size_pt=size, bold=bold)
    return p


def style_table_academic(tbl, headers, rows):
    """Apply clean, standard Vietnamese academic table styling (Times New Roman 11.5pt, thin borders, shaded header)."""
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tblPr = tbl._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '  <w:top w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        '  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        '  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="BFBFBF"/>'
        '  <w:left w:val="none"/>'
        '  <w:right w:val="none"/>'
        '  <w:insideV w:val="none"/>'
        "</w:tblBorders>"
    )
    for old in tblPr.findall(qn("w:tblBorders")):
        tblPr.remove(old)
    tblPr.append(borders)

    # Set table width to 100% (15.5 cm)
    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), "5000")
    tblW.set(qn("w:type"), "pct")
    for old in tblPr.findall(qn("w:tblW")):
        tblPr.remove(old)
    tblPr.append(tblW)

    def fill_row(row, vals, is_hdr=False):
        if is_hdr:
            trPr = row._tr.get_or_add_trPr()
            trPr.append(OxmlElement("w:tblHeader"))
        for ci, val in enumerate(vals):
            cell = row.cells[ci]
            tcPr = cell._tc.get_or_add_tcPr()
            # Cell padding
            tcMar = parse_xml(
                f'<w:tcMar {nsdecls("w")}>'
                '  <w:top w:w="70" w:type="dxa"/>'
                '  <w:bottom w:w="70" w:type="dxa"/>'
                '  <w:left w:w="90" w:type="dxa"/>'
                '  <w:right w:w="90" w:type="dxa"/>'
                "</w:tcMar>"
            )
            tcPr.append(tcMar)
            if is_hdr:
                shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{HEADER_BG}"/>')
                tcPr.append(shd)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if is_hdr else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.15
            p.text = ""
            r = p.add_run(val)
            set_run_font(r, size_pt=11.5, bold=is_hdr)

    fill_row(tbl.rows[0], headers, is_hdr=True)
    for ri, rdata in enumerate(rows):
        fill_row(tbl.rows[ri + 1], rdata, is_hdr=False)


def extract_source_content(src_path):
    """Extract ordered body elements from Chương 1 through Phụ lục A, plus Tóm tắt and Chữ viết tắt."""
    src = docx.Document(str(src_path))
    body = src.element.body

    # Map paragraph/table XML elements to python-docx objects
    p_map = {p._p: p for p in src.paragraphs}
    t_map = {t._tbl: t for t in src.tables}

    abstract_paras = []
    abbrevs = []
    main_items = []  # list of dicts: ('p', style, text, image_bytes) or ('tbl', headers, rows)

    state = "before_abs"
    for child in body:
        if child in p_map:
            p = p_map[child]
            txt = p.text.strip()
            st = p.style.name

            # Check for embedded image
            img_bytes = None
            blips = child.findall(".//{http://schemas.openxmlformats.org/drawingml/2006/main}blip")
            if blips:
                rId = blips[0].attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed")
                if rId and rId in src.part.related_parts:
                    img_bytes = src.part.related_parts[rId].blob

            if txt == "Tóm tắt" and state == "before_abs":
                state = "in_abs"
                continue
            if txt == "Chữ viết tắt" and state == "in_abs":
                state = "in_abbr"
                continue
            if txt == "Mục lục" and state == "in_abbr":
                state = "in_toc"
                continue
            if txt == "CHƯƠNG 1" and state == "in_toc":
                state = "in_main"

            if state == "in_abs" and txt and not txt.startswith("Từ khóa"):
                abstract_paras.append(txt)
            elif state == "in_abbr" and txt:
                parts = re.split(r"\t+|\s{2,}", txt, maxsplit=1)
                if len(parts) == 2:
                    abbrevs.append((parts[0].strip(), parts[1].strip()))
            elif state == "in_main":
                if txt == "Tài liệu tham khảo":
                    state = "in_refs"
                    continue
                if txt or img_bytes:
                    main_items.append({"type": "p", "style": st, "text": txt, "img": img_bytes})
            elif state == "in_refs":
                if txt.startswith("Phụ lục A"):
                    state = "in_appendix"
                    main_items.append({"type": "appendix_start", "text": txt})
            elif state == "in_appendix":
                if txt or img_bytes:
                    main_items.append({"type": "p", "style": st, "text": txt, "img": img_bytes})
        elif child in t_map and state in ("in_main", "in_appendix"):
            tbl = t_map[child]
            rows = [[c.text.strip().replace("\n", " ") for c in r.cells] for r in tbl.rows]
            if rows:
                main_items.append({"type": "tbl", "headers": rows[0], "rows": rows[1:]})

    return abstract_paras, abbrevs, main_items


def build_formatted_report():
    if not BACKUP_DOCX.exists():
        BACKUP_DOCX.write_bytes(SRC_DOCX.read_bytes())

    abstract_paras, abbrevs, main_items = extract_source_content(BACKUP_DOCX)

    # Collect lists for TOC, Tables, Figures
    toc_chapters_sections = []
    table_captions = []
    figure_captions = []

    pending_kicker = None
    for item in main_items:
        if item["type"] == "p":
            st, txt = item["style"], item["text"]
            if st == "Kicker":
                pending_kicker = txt  # e.g., CHƯƠNG 1
            elif st == "Heading 1":
                title = f"{pending_kicker}. {txt.upper()}" if pending_kicker else txt.upper()
                toc_chapters_sections.append((title, True))
                pending_kicker = None
            elif st == "Heading 2" and re.match(r"^\d+\.\d+\s+", txt):
                toc_chapters_sections.append((txt, False))
            elif st == "Table caption" and txt.startswith("Bảng "):
                table_captions.append(txt)
            elif st == "Figure label" and txt.startswith("Hình "):
                figure_captions.append(txt)
        elif item["type"] == "appendix_start":
            toc_chapters_sections.append(("TÀI LIỆU THAM KHẢO", True))
            toc_chapters_sections.append(("PHỤ LỤC A. HIỆN VẬT VÀ CÁCH KIỂM TRA KẾT QUẢ", True))

    doc = docx.Document()
    # Set default Normal style to Times New Roman 13pt
    normal_style = doc.styles["Normal"]
    normal_style.font.name = FONT_NAME
    normal_style.font.size = Pt(13)
    normal_style.font.color.rgb = BLACK

    # =========================================================================
    # SECTION 1: OUTER COVER (Phụ lục 1) — double border, no page number
    # =========================================================================
    s1 = doc.sections[0]
    configure_section_a4(s1, left_cm=3.0, right_cm=2.5, top_cm=2.5, bottom_cm=2.5)
    add_page_border(s1)
    clear_header_footer(s1)

    add_p(doc, "ỦY BAN NHÂN DÂN THÀNH PHỐ HỒ CHÍ MINH", size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=2, line_spacing=1.15)
    add_p(doc, "TRƯỜNG ĐẠI HỌC SÀI GÒN", size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2, line_spacing=1.15)
    add_p(doc, "KHOA CÔNG NGHỆ THÔNG TIN", size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=24, line_spacing=1.15)

    # Logo placeholder box (centered)
    logo_tbl = doc.add_table(rows=1, cols=1)
    logo_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = logo_tbl.cell(0, 0)
    cell.width = Cm(3.8)
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        '  <w:top w:val="dashed" w:sz="6" w:space="0" w:color="808080"/>'
        '  <w:left w:val="dashed" w:sz="6" w:space="0" w:color="808080"/>'
        '  <w:bottom w:val="dashed" w:sz="6" w:space="0" w:color="808080"/>'
        '  <w:right w:val="dashed" w:sz="6" w:space="0" w:color="808080"/>'
        "</w:tcBorders>"
    ))
    lp = cell.paragraphs[0]
    lp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    lp.paragraph_format.space_before = Pt(28)
    lp.paragraph_format.space_after = Pt(28)
    lr = lp.add_run("[Chèn Logo Trường]")
    set_run_font(lr, size_pt=11, italic=True, color=RGBColor(100, 100, 100))

    add_p(doc, "BÁO CÁO NGHIÊN CỨU KHOA HỌC", size=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=28, space_after=14, line_spacing=1.2)
    add_p(doc, "Đề tài:", size=14, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=8, line_spacing=1.2)

    # Inverted pyramid (hình thang ngược), bold, uppercase, 16pt
    add_p(doc, "NGHIÊN CỨU VÀ TÁI HIỆN MỘT PHẦN MÔ HÌNH MẠNG NƠ-RON", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=4, line_spacing=1.25)
    add_p(doc, "TÍCH CHẬP TRONG NHẬN DẠNG HOẠT ĐỘNG CON NGƯỜI", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=4, line_spacing=1.25)
    add_p(doc, "TỪ CẢM BIẾN ĐIỆN THOẠI THÔNG MINH", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=36, line_spacing=1.25)

    # Student metadata block (14pt, aligned left indented cleanly)
    for line in (
        "Sinh viên thực hiện:\t[Họ và tên sinh viên / Nhóm thực hiện]",
        "Mã số sinh viên:\t[Mã số sinh viên]",
        "Lớp:\t[Tên lớp]",
        "Ngành:\tKhoa học dữ liệu",
        "Mã ngành:\t[Mã ngành]",
    ):
        p = add_p(doc, "", size=14, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=3, space_after=3, line_spacing=1.3, left_indent_cm=2.2)
        p.paragraph_format.tab_stops.add_tab_stop(Cm(7.2), WD_TAB_ALIGNMENT.LEFT)
        k, v = line.split("\t")
        rk = p.add_run(k + "\t")
        set_run_font(rk, size_pt=14, bold=True)
        rv = p.add_run(v)
        set_run_font(rv, size_pt=14, bold=False)

    add_p(doc, "TP. Hồ Chí Minh, năm 2026", size=13, bold=False, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=60, space_after=0, line_spacing=1.15)

    # =========================================================================
    # SECTION 1B: INNER COVER (Phụ lục 2) — no border, no page number
    # =========================================================================
    s1b = doc.add_section(WD_SECTION.NEW_PAGE)
    configure_section_a4(s1b, left_cm=3.5, right_cm=2.0, top_cm=2.5, bottom_cm=2.5)
    clear_header_footer(s1b)

    add_p(doc, "TRƯỜNG ĐẠI HỌC SÀI GÒN", size=13, bold=False, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=2, line_spacing=1.2)
    add_p(doc, "KHOA CÔNG NGHỆ THÔNG TIN", size=13, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=30, line_spacing=1.2)
    add_p(doc, "[HỌ VÀ TÊN SINH VIÊN / NHÓM THỰC HIỆN]", size=13, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=36, line_spacing=1.2)

    add_p(doc, "NGHIÊN CỨU VÀ TÁI HIỆN MỘT PHẦN MÔ HÌNH MẠNG NƠ-RON", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=4, line_spacing=1.25)
    add_p(doc, "TÍCH CHẬP TRONG NHẬN DẠNG HOẠT ĐỘNG CON NGƯỜI", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=4, line_spacing=1.25)
    add_p(doc, "TỪ CẢM BIẾN ĐIỆN THOẠI THÔNG MINH", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=42, line_spacing=1.25)

    add_p(doc, "BÁO CÁO NGHIÊN CỨU KHOA HỌC", size=13, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=4, line_spacing=1.25)
    add_p(doc, "(NGÀNH KHOA HỌC DỮ LIỆU)", size=13, bold=False, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=36, line_spacing=1.25)

    add_p(doc, "Hướng dẫn Khoa học:", size=13, bold=False, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=4, line_spacing=1.25)
    add_p(doc, "[HỌC HÀM, HỌC VỊ. HỌ VÀ TÊN GIẢNG VIÊN HƯỚNG DẪN]", size=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=72, line_spacing=1.25)

    add_p(doc, "Thành phố Hồ Chí Minh", size=13, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=4, line_spacing=1.2)
    add_p(doc, "Tháng 11 năm 2026", size=13, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=0, line_spacing=1.2)

    # =========================================================================
    # SECTION 2: FRONT MATTER (Roman lowercase page numbers starting at iii)
    # =========================================================================
    s2 = doc.add_section(WD_SECTION.NEW_PAGE)
    configure_section_a4(s2)
    clear_header_footer(s2)
    set_page_number_format(s2, fmt="lowerRoman", start=3)
    add_centered_page_number_footer(s2)

    # Phụ lục 3: LỜI CAM ĐOAN
    add_p(doc, "LỜI CAM ĐOAN", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=18)
    add_p(doc, "Nhóm chúng tôi xin cam đoan đây là công trình nghiên cứu khoa học do nhóm trực tiếp thực hiện dưới sự hướng dẫn của giảng viên môn Phương pháp nghiên cứu khoa học trong Khoa học dữ liệu.",
          size=13, first_line_cm=1.0)
    add_p(doc, "Các số liệu, mã nguồn, kết quả thực nghiệm và phân tích trình bày trong báo cáo là hoàn toàn trung thực, có thể tái kiểm chứng độc lập thông qua bộ hiện vật đi kèm, và chưa từng được công bố trong bất kỳ công trình nào khác. Mọi tài liệu tham khảo và bộ dữ liệu công khai đều được trích dẫn đầy đủ, rõ ràng.",
          size=13, first_line_cm=1.0, space_after=36)
    add_p(doc, "Thành phố Hồ Chí Minh, ngày ... tháng 11 năm 2026", size=13, italic=True, align=WD_ALIGN_PARAGRAPH.RIGHT, space_after=6)
    add_p(doc, "Đại diện nhóm thực hiện", size=13, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT, space_after=4)
    add_p(doc, "(Ký tên và ghi rõ họ và tên)", size=12, italic=True, align=WD_ALIGN_PARAGRAPH.RIGHT, space_after=0)

    # Phụ lục 4: CẢM TẠ
    add_p(doc, "CẢM TẠ", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=18, page_break_before=True)
    add_p(doc, "Để hoàn thành báo cáo nghiên cứu khoa học này, nhóm chúng tôi xin bày tỏ lòng biết ơn chân thành đến giảng viên hướng dẫn môn Phương pháp nghiên cứu khoa học trong Khoa học dữ liệu đã tận tình truyền đạt kiến thức về thiết kế thực nghiệm, tư duy phản biện khoa học và phương pháp trình bày học thuật.",
          size=13, first_line_cm=1.0)
    add_p(doc, "Nhóm cũng xin gửi lời cảm ơn đến quý Thầy Cô Khoa Công nghệ Thông tin, Trường Đại học Sài Gòn đã tạo điều kiện thuận lợi về học thuật trong suốt quá trình học tập và nghiên cứu. Đồng thời, nhóm trân trọng cảm ơn các tác giả của bộ dữ liệu công khai UCI HAR (Anguita và cộng sự, 2013) cùng công trình nền tảng của Ronao và Cho (2016) đã cung cấp nguồn tư liệu và dữ liệu chuẩn mực cho nghiên cứu.",
          size=13, first_line_cm=1.0)
    add_p(doc, "Dù đã cố gắng kiểm soát chặt chẽ quy trình thực nghiệm và rà soát kỹ lưỡng nội dung, báo cáo khó tránh khỏi những thiếu sót nhất định. Nhóm rất mong nhận được ý kiến đóng góp quý báu từ quý Thầy Cô để tiếp tục hoàn thiện hơn trong các nghiên cứu tiếp theo.",
          size=13, first_line_cm=1.0, space_after=24)
    add_p(doc, "Xin trân trọng cảm ơn!", size=13, italic=True, align=WD_ALIGN_PARAGRAPH.RIGHT)

    # Phụ lục 6: TÓM TẮT (<= 1 page, 13pt)
    add_p(doc, "TÓM TẮT", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=14, page_break_before=True)
    for ap in abstract_paras:
        add_p(doc, ap, size=13, first_line_cm=1.0, space_after=6, line_spacing=1.35)
    p_kw = add_p(doc, "", size=13, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=6, space_after=0, line_spacing=1.35)
    rk1 = p_kw.add_run("Từ khóa: ")
    set_run_font(rk1, size_pt=13, bold=True)
    rk2 = p_kw.add_run("nhận dạng hoạt động con người (HAR), UCI HAR, CNN 1D, cảm biến điện thoại, chia dữ liệu theo người, RBF-SVM, t-SNE, độ hiệu chỉnh xác suất (ECE).")
    set_run_font(rk2, size_pt=13, italic=True)

    # Phụ lục 7: MỤC LỤC
    add_p(doc, "MỤC LỤC", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=12, page_break_before=True)
    add_p(doc, "TRANG", size=12, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT, space_before=0, space_after=4, line_spacing=1.15)
    for lbl, pg in (
        ("Trang tựa", "i"),
        ("Trang bìa trong", "ii"),
        ("Lời cam đoan", "iii"),
        ("Cảm tạ", "iv"),
        ("Tóm tắt", "v"),
        ("Mục lục", "vi"),
        ("Danh sách các chữ viết tắt", "vii"),
        ("Danh sách các bảng", "viii"),
        ("Danh sách các hình", "ix"),
    ):
        add_toc_line(doc, lbl, pg, bold=False, indent_cm=0.0, size=13)
    for lbl, is_ch in toc_chapters_sections:
        add_toc_line(doc, lbl, "0", bold=is_ch, indent_cm=0.0 if is_ch else 0.7, size=13)

    # Phụ lục 8: DANH SÁCH CÁC CHỮ VIẾT TẮT
    add_p(doc, "DANH SÁCH CÁC CHỮ VIẾT TẮT", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=14, page_break_before=True)
    abbr_tbl = doc.add_table(rows=1 + len(abbrevs), cols=2)
    style_table_academic(abbr_tbl, ["Chữ viết tắt", "Giải thích"], abbrevs)

    # Phụ lục 9: DANH SÁCH CÁC BẢNG
    add_p(doc, "DANH SÁCH CÁC BẢNG", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=12, page_break_before=True)
    p_th = add_p(doc, "", size=12, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=4, line_spacing=1.15)
    p_th.paragraph_format.tab_stops.add_tab_stop(Cm(15.5), WD_TAB_ALIGNMENT.RIGHT)
    r_th = p_th.add_run("BẢNG\tTRANG")
    set_run_font(r_th, size_pt=12, bold=True)
    for cap in table_captions:
        add_toc_line(doc, cap, "0", bold=False, indent_cm=0.0, size=12.5)

    # Phụ lục 10: DANH SÁCH CÁC HÌNH
    add_p(doc, "DANH SÁCH CÁC HÌNH", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=12, page_break_before=True)
    p_fh = add_p(doc, "", size=12, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=4, line_spacing=1.15)
    p_fh.paragraph_format.tab_stops.add_tab_stop(Cm(15.5), WD_TAB_ALIGNMENT.RIGHT)
    r_fh = p_fh.add_run("HÌNH\tTrang")
    set_run_font(r_fh, size_pt=12, bold=True)
    for cap in figure_captions:
        # Shorten overly long captions in List of Figures to first sentence
        short_cap = cap.split(". ", 2)
        display_cap = f"{short_cap[0]}. {short_cap[1]}." if len(short_cap) >= 2 else cap
        add_toc_line(doc, display_cap, "0", bold=False, indent_cm=0.0, size=12.5)

    # =========================================================================
    # SECTION 3: MAIN CONTENT (Arabic page numbers starting at 1)
    # =========================================================================
    s3 = doc.add_section(WD_SECTION.NEW_PAGE)
    configure_section_a4(s3)
    clear_header_footer(s3)
    set_page_number_format(s3, fmt="decimal", start=1)
    add_centered_page_number_footer(s3)

    pending_kicker = None
    first_chapter = True

    def write_references():
        add_p(doc, "TÀI LIỆU THAM KHẢO", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER,
              space_before=0, space_after=16, page_break_before=True, style="Heading 1")
        # Sorted alphabetically by first author's surname per Phụ lục 11
        refs = [
            "Anguita D., Ghio A., Oneto L., Parra X. and Reyes-Ortiz J.L., 2013. A public domain dataset for human activity recognition using smartphones. Proceedings of the 21st European Symposium on Artificial Neural Networks, Computational Intelligence and Machine Learning (ESANN), Bruges, Belgium, pp. 437–442.",
            "Oluwalade B., Neela S., Wawira J., Adejumo T. and Purkayastha S., 2021. Human activity recognition using deep learning models on smartphones and smartwatches sensor data. arXiv:2103.03836v1 (HEALTHINF 2021).",
            "Ordóñez F.J. and Roggen D., 2016. Deep convolutional and LSTM recurrent neural networks for multimodal wearable activity recognition. Sensors, 16(1): 115. https://doi.org/10.3390/s16010115",
            "Ronao C.A. and Cho S.-B., 2016. Human activity recognition with smartphone sensors using deep learning neural networks. Expert Systems with Applications, 59: 235–244. https://doi.org/10.1016/j.eswa.2016.04.032",
            "Zhang S., Li Y., Zhang S., Shahabi F., Xia S., Deng Y. and Alshurafa N., 2022. Deep learning in human activity recognition with wearable sensors: A review on advances. Sensors, 22(4): 1476. https://doi.org/10.3390/s22041476",
        ]
        for ref in refs:
            p = add_p(doc, ref, size=13, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=2, space_after=6, line_spacing=1.35, left_indent_cm=1.0)
            p.paragraph_format.first_line_indent = Cm(-1.0)

        add_p(doc, "Nguồn dữ liệu thực nghiệm", size=13, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=12, space_after=4)
        add_p(doc, "Tín hiệu và tệp mô tả đi kèm được lưu trong Dataset/UCI HAR Dataset. Các bảng và hình của nhóm sử dụng những hiện vật liệt kê ở Phụ lục A. Vị trí trích dẫn chi tiết của bài gốc và các công trình liên quan được ghi trong docs/research/literature-matrix.md.",
              size=13, first_line_cm=1.0)

    for item in main_items:
        if item["type"] == "appendix_start":
            write_references()
            add_p(doc, "PHỤ LỤC A. HIỆN VẬT VÀ CÁCH KIỂM TRA KẾT QUẢ", size=16, bold=True,
                  align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=14, page_break_before=True, style="Heading 1")
            continue

        if item["type"] == "tbl":
            tbl = doc.add_table(rows=1 + len(item["rows"]), cols=len(item["headers"]))
            style_table_academic(tbl, item["headers"], item["rows"])
            continue

        st, txt, img = item["style"], item["text"], item["img"]
        if st == "Kicker":
            pending_kicker = txt
            continue

        if st == "Heading 1":
            full_title = f"{pending_kicker}. {txt.upper()}" if pending_kicker else txt.upper()
            pending_kicker = None
            add_p(doc, full_title, size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER,
                  space_before=0, space_after=14, line_spacing=1.25,
                  page_break_before=not first_chapter, keep_with_next=True, style="Heading 1")
            first_chapter = False
        elif st == "Heading 2":
            add_p(doc, txt, size=14, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT,
                  space_before=12, space_after=6, line_spacing=1.3, keep_with_next=True, style="Heading 2")
        elif st == "Heading 3":
            add_p(doc, txt, size=13, bold=True, italic=True, align=WD_ALIGN_PARAGRAPH.LEFT,
                  space_before=8, space_after=4, line_spacing=1.3, keep_with_next=True)
        elif st == "Table caption":
            add_p(doc, txt, size=12, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT,
                  space_before=8, space_after=4, line_spacing=1.2, keep_with_next=True)
        elif st == "Source line":
            add_p(doc, txt, size=11, italic=True, align=WD_ALIGN_PARAGRAPH.LEFT,
                  space_before=3, space_after=8, line_spacing=1.15)
        elif img is not None:
            p_img = add_p(doc, "", size=12, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=8, space_after=3, line_spacing=1.0, keep_with_next=True)
            p_img.add_run().add_picture(io.BytesIO(img), width=Inches(5.85))
        elif st == "Figure label":
            add_p(doc, txt, size=12, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER,
                  space_before=2, space_after=10, line_spacing=1.2)
        elif txt.startswith("python -m "):
            p_code = add_p(doc, txt, size=11.5, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=4, space_after=6, line_spacing=1.15, left_indent_cm=1.0)
            for r in p_code.runs:
                r.font.name = "Consolas"
        else:
            add_p(doc, txt, size=13, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
                  space_before=0, space_after=6, line_spacing=1.5, first_line_cm=1.0)

    doc.save(str(OUT_DOCX))
    print(f"Reformatted report saved to {OUT_DOCX}")
    print(f"Front matter + Main: {len(doc.paragraphs)} paragraphs, {len(doc.tables)} tables, {len(table_captions)} tables listed, {len(figure_captions)} figures listed.")


if __name__ == "__main__":
    build_formatted_report()
