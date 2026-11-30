"""Build a 15-slide, 20-minute storytelling PowerPoint deck in the airy Mint-Teal modern style.

Inspired by modern tech/medical-AI presentation aesthetics:
- Bright mint-white canvas (#F3FCFB / #FFFFFF) with subtle soft-teal geometric accents
- Vibrant Emerald-Teal (#0D9488 / #0E9F9A) primary + Deep Teal (#0F5C63) headers + Warm Coral (#DC4A17) highlights
- Diverse layouts: Airy Cover, Numbered 01/02/03 Cards, 4-Node Horizontal Timeline, Hero Top-Band + Floating Cards,
  Big Vertical KPI Pillars, Chart + Insight Splits, 2x2 Validity Grid, and matching Airy Thank-You Slide.

Output: report/Slide_Thuyet_Trinh_HAR_CNN_20p.pptx
"""
from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
OUT_PPTX = ROOT / "report" / "Slide_Thuyet_Trinh_HAR_CNN_20p.pptx"

FIG_RPT = ROOT / "report" / "figures"
FIG_RES = ROOT / "results" / "figures"
FIG_V2 = ROOT / "results_academic_v2" / "figures"

# Mint-Teal Modern Palette
TEAL_MAIN = RGBColor(0x0E, 0x9F, 0x9A)     # Vibrant signature teal
TEAL_DARK = RGBColor(0x0A, 0x5C, 0x63)     # Deep teal for strong titles/headers
TEAL_LIGHT = RGBColor(0xD5, 0xF5, 0xF2)    # Soft mint pill/circle fill
TEAL_SOFT = RGBColor(0xEA, 0xFA, 0xF8)     # Very light mint card tint
BG_CANVAS = RGBColor(0xF4, 0xFC, 0xFB)     # Bright airy mint-white canvas
GHOST_NUM = RGBColor(0xC6, 0xEC, 0xE8)     # Subtle big ghost numbers (01, 02, 03)
CORAL = RGBColor(0xD9, 0x47, 0x01)         # Warm alert/plot-twist accent
CORAL_SOFT = RGBColor(0xFF, 0xF4, 0xED)    # Soft warm tint for error callouts
AMBER = RGBColor(0xB4, 0x53, 0x09)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
TEXT_DARK = RGBColor(0x1E, 0x29, 0x3B)
TEXT_MUTED = RGBColor(0x47, 0x55, 0x69)
BORDER_MINT = RGBColor(0xB8, 0xE6, 0xE1)

FONT = "Segoe UI"


def set_bg(slide, color=BG_CANVAS):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_decor_blobs(slide, cover_mode=False):
    """Add subtle airy mint-teal decorative circles in background corners (no overlap with text)."""
    if cover_mode:
        c1 = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(-1.8), Inches(-1.6), Inches(5.2), Inches(5.2))
        c1.fill.solid()
        c1.fill.fore_color.rgb = TEAL_SOFT
        c1.line.fill.background()

        c2 = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(10.0), Inches(4.2), Inches(5.0), Inches(5.0))
        c2.fill.solid()
        c2.fill.fore_color.rgb = TEAL_LIGHT
        c2.line.fill.background()

        c3 = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(10.6), Inches(-1.2), Inches(3.6), Inches(3.6))
        c3.fill.solid()
        c3.fill.fore_color.rgb = TEAL_SOFT
        c3.line.fill.background()
    else:
        c1 = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(11.4), Inches(-1.1), Inches(3.0), Inches(3.0))
        c1.fill.solid()
        c1.fill.fore_color.rgb = TEAL_SOFT
        c1.line.fill.background()

        c2 = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(-1.3), Inches(5.8), Inches(2.8), Inches(2.8))
        c2.fill.solid()
        c2.fill.fore_color.rgb = TEAL_SOFT
        c2.line.fill.background()


def add_textbox(slide, left, top, width, height, text="", size=14, bold=False, italic=False,
                color=TEXT_DARK, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, line_spacing=1.18):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    if text:
        lines = text.split("\n")
        for i, ln in enumerate(lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = align
            p.line_spacing = line_spacing
            r = p.add_run()
            r.text = ln
            r.font.name = FONT
            r.font.size = Pt(size)
            r.font.bold = bold
            r.font.italic = italic
            r.font.color.rgb = color
    return tb


def add_pill(slide, left, top, width, height, text, bg=TEAL_LIGHT, fg=TEAL_DARK, size=11, bold=True, border=None):
    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    pill.adjustments[0] = 0.5
    pill.fill.solid()
    pill.fill.fore_color.rgb = bg
    if border:
        pill.line.color.rgb = border
        pill.line.width = Pt(1.0)
    else:
        pill.line.fill.background()
    tf = pill.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.name = FONT
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = fg
    return pill


def add_circle_badge(slide, left, top, diameter, text, bg=TEAL_MAIN, fg=WHITE, size=14):
    circ = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(left), Inches(top), Inches(diameter), Inches(diameter))
    circ.fill.solid()
    circ.fill.fore_color.rgb = bg
    circ.line.fill.background()
    tf = circ.text_frame
    tf.word_wrap = False
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.name = FONT
    r.font.size = Pt(size)
    r.font.bold = True
    r.font.color.rgb = fg
    return circ


def add_numbered_card(slide, left, top, width, height, num_str, title, body, accent=TEAL_MAIN, fill_color=WHITE):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.adjustments[0] = 0.06
    card.fill.solid()
    card.fill.fore_color.rgb = fill_color
    card.line.color.rgb = BORDER_MINT
    card.line.width = Pt(1.2)

    # Big subtle ghost number at top-right (signature look from reference)
    add_textbox(slide, left + width - 1.15, top + 0.08, 1.0, 0.72, num_str, size=34, bold=True, color=GHOST_NUM, align=PP_ALIGN.RIGHT)
    # Circular icon badge at top-left
    add_circle_badge(slide, left + 0.22, top + 0.20, 0.50, num_str, bg=accent, fg=WHITE, size=13)
    # Title & Body
    add_textbox(slide, left + 0.22, top + 0.82, width - 0.44, 0.55, title, size=14.5, bold=True, color=TEAL_DARK)
    add_textbox(slide, left + 0.22, top + 1.38, width - 0.44, height - 1.52, body, size=12.5, color=TEXT_DARK, line_spacing=1.28)


def add_clean_card(slide, left, top, width, height, title, body, accent=TEAL_MAIN, fill_color=WHITE, title_size=13.5, body_size=12.2):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.adjustments[0] = 0.05
    card.fill.solid()
    card.fill.fore_color.rgb = fill_color
    card.line.color.rgb = BORDER_MINT if accent != CORAL else RGBColor(0xFD, 0xBA, 0x74)
    card.line.width = Pt(1.2)
    # Left thin vertical accent pill
    bar = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left + 0.14), Inches(top + 0.18), Inches(0.08), Inches(0.32))
    bar.fill.solid()
    bar.fill.fore_color.rgb = accent
    bar.line.fill.background()

    has_two_line_title = "\n" in title
    if height <= 1.25:
        title_top, title_h, body_offset = top + 0.12, 0.32, 0.44
    elif has_two_line_title:
        title_top, title_h, body_offset = top + 0.14, 0.58, 0.78
    else:
        title_top, title_h, body_offset = top + 0.15, 0.42, 0.60
    add_textbox(slide, left + 0.30, title_top, width - 0.44, title_h, title, size=title_size, bold=True, color=accent if accent == CORAL else TEAL_DARK)
    add_textbox(slide, left + 0.18, top + body_offset, width - 0.36, height - body_offset - 0.08, body, size=body_size, color=TEXT_DARK, line_spacing=1.20 if height <= 1.25 else 1.25)


def add_kpi_pillar(slide, left, top, width, height, value, title, sub="", filled=True, accent=TEAL_MAIN):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.adjustments[0] = 0.08
    card.fill.solid()
    card.fill.fore_color.rgb = accent if filled else WHITE
    if filled:
        card.line.fill.background()
    else:
        card.line.color.rgb = BORDER_MINT
        card.line.width = Pt(1.3)

    val_color = WHITE if filled else accent
    txt_color = RGBColor(0xE6, 0xFF, 0xFA) if filled else TEXT_DARK
    sub_color = RGBColor(0xCC, 0xFB, 0xF1) if filled else TEXT_MUTED

    if height <= 1.40:
        val_top, val_size, title_top, sub_top = top + 0.10, 23, top + 0.60, top + 0.94
    else:
        val_top, val_size, title_top, sub_top = top + 0.16, 26, top + 0.76, top + 1.14

    add_textbox(slide, left + 0.12, val_top, width - 0.24, 0.52, value, size=val_size, bold=True, color=val_color, align=PP_ALIGN.CENTER)
    add_textbox(slide, left + 0.12, title_top, width - 0.24, 0.34, title, size=11.5, bold=True, color=txt_color, align=PP_ALIGN.CENTER)
    if sub:
        add_textbox(slide, left + 0.12, sub_top, width - 0.24, max(height - (sub_top - top) - 0.06, 0.26), sub, size=10.2, color=sub_color, align=PP_ALIGN.CENTER)


def add_picture_card(slide, img_path, left, top, width, height, pad=0.10):
    """Place a crisp white rounded frame behind an aspect-ratio-preserved figure."""
    frame = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    frame.adjustments[0] = 0.03
    frame.fill.solid()
    frame.fill.fore_color.rgb = WHITE
    frame.line.color.rgb = BORDER_MINT
    frame.line.width = Pt(1.0)

    max_w, max_h = width - 2 * pad, height - 2 * pad
    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio = min(max_w / iw, max_h / ih)
    w, h = iw * ratio, ih * ratio
    x = left + (width - w) / 2
    y = top + (height - h) / 2
    slide.shapes.add_picture(str(img_path), Inches(x), Inches(y), width=Inches(w), height=Inches(h))


def add_table(slide, left, top, width, height, headers, rows, font_size=11.2, col_widths=None):
    tbl_shape = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(left), Inches(top), Inches(width), Inches(height))
    tbl = tbl_shape.table
    if col_widths:
        for i, cw in enumerate(col_widths):
            tbl.columns[i].width = Inches(cw)

    def fmt_cell(cell, text, is_hdr=False, bold=False, align=PP_ALIGN.CENTER, bg=None, fg=None):
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        if bg:
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
        p = cell.text_frame.paragraphs[0]
        p.alignment = align
        r = p.add_run()
        r.text = str(text)
        r.font.name = FONT
        r.font.size = Pt(font_size)
        r.font.bold = is_hdr or bold
        r.font.color.rgb = fg if fg else (WHITE if is_hdr else TEXT_DARK)

    for ci, h in enumerate(headers):
        fmt_cell(tbl.cell(0, ci), h, is_hdr=True, bg=TEAL_DARK)
    for ri, rdata in enumerate(rows):
        row_bg = WHITE if ri % 2 == 0 else TEAL_SOFT
        fg_override = None
        is_hl = False
        if "RBF-SVM" in str(rdata[0]):
            row_bg = CORAL_SOFT
            is_hl = True
        elif "CNN-B" in str(rdata[0]):
            row_bg = TEAL_LIGHT
            is_hl = True
        for ci, val in enumerate(rdata):
            al = PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER
            fmt_cell(tbl.cell(ri + 1, ci), val, bold=is_hl and ci in (0, 2, 3), align=al, bg=row_bg, fg=fg_override)
    return tbl_shape


def add_chrome(slide, slide_num, total, badge, title, notes_text):
    set_bg(slide, BG_CANVAS)
    add_decor_blobs(slide, cover_mode=False)

    # Top thin teal accent bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.08))
    bar.fill.solid()
    bar.fill.fore_color.rgb = TEAL_MAIN
    bar.line.fill.background()

    # Pill badge + Action title
    add_pill(slide, 0.55, 0.22, 4.75, 0.30, badge.upper(), bg=TEAL_LIGHT, fg=TEAL_DARK, size=9.5, bold=True)
    add_textbox(slide, 0.55, 0.56, 12.23, 0.58, title, size=20.5, bold=True, color=TEAL_DARK)

    # Footer
    add_textbox(slide, 0.55, 7.12, 9.5, 0.28,
                "Khoa Toán - Ứng dụng • Trường Đại học Sài Gòn  |  Nhận dạng hoạt động con người bằng 1D CNN",
                size=9.5, color=TEXT_MUTED)
    add_pill(slide, 11.95, 7.10, 0.85, 0.28, f"{slide_num} / {total}", bg=TEAL_LIGHT, fg=TEAL_DARK, size=9.5, bold=True)

    slide.notes_slide.notes_text_frame.text = notes_text


def main():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]
    TOTAL = 16

    # =========================================================================
    # SLIDE 1: AIRY MINT-TEAL COVER (Matching reference Cover Slide)
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, WHITE)
    add_decor_blobs(s1, cover_mode=True)

    # Subtle top teal strip
    top_s = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.10))
    top_s.fill.solid()
    top_s.fill.fore_color.rgb = TEAL_MAIN
    top_s.line.fill.background()

    add_textbox(s1, 1.0, 0.95, 11.33, 0.38, "TRƯỜNG ĐẠI HỌC SÀI GÒN", size=14, bold=True, color=TEAL_MAIN, align=PP_ALIGN.CENTER)
    add_textbox(s1, 1.0, 1.32, 11.33, 0.35, "KHOA TOÁN - ỨNG DỤNG  •  PHƯƠNG PHÁP NGHIÊN CỨU KHOA HỌC TRONG KHOA HỌC DỮ LIỆU",
                size=11.5, bold=False, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    add_textbox(s1, 0.8, 2.05, 11.73, 1.05, "NHẬN DẠNG HOẠT ĐỘNG CON NGƯỜI", size=38, bold=True, color=TEAL_MAIN, align=PP_ALIGN.CENTER)
    add_textbox(s1, 0.8, 3.00, 11.73, 0.72, "TỪ CẢM BIẾN ĐIỆN THOẠI BẰNG 1D CNN", size=27, bold=True, color=TEAL_DARK, align=PP_ALIGN.CENTER)

    add_textbox(s1, 1.5, 3.92, 10.33, 0.85,
                "Nhìn lại quá trình tái hiện có kiểm soát Ronao & Cho (2016):\nChỗ nào 1D CNN làm rất tốt, chỗ nào còn yếu, và vì sao lại như thế?",
                size=15, italic=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    # Center pill badge (exact signature detail from reference cover!)
    add_pill(s1, 3.65, 5.25, 6.03, 0.52,
             "Trình bày  |  Nhóm nghiên cứu Khoa học Dữ liệu — 2026",
             bg=WHITE, fg=TEAL_DARK, size=12.5, bold=True, border=TEAL_MAIN)

    add_textbox(s1, 1.5, 6.20, 10.33, 0.45,
                "SV thực hiện: [Họ tên thành viên]   •   GVHD: [Học hàm, học vị. Họ tên GVHD]",
                size=11.5, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    s1.notes_slide.notes_text_frame.text = (
        "[0:00 - 1:00] Mở đầu (Hook):\n"
        "- Chiếc điện thoại bên hông mỗi người luôn mang gia tốc kế và con quay hồi chuyển.\n"
        "- Câu hỏi đặt ra: Một mạng 1D CNN gọn nhẹ có thể thay thế 561 đặc trưng thủ công để nhận dạng hoạt động trên NGƯỜI DÙNG HOÀN TOÀN MỚI không?\n"
        "- Hôm nay nhóm kể lại toàn bộ hành trình điều tra khoa học có khóa SHA-256 trước khi chạm vào tập test."
    )

    # =========================================================================
    # SLIDE 2: 3 NUMBERED CARDS (01 / 02 / 03 — Matching Row 1 Col 2!)
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    add_chrome(
        s2, 2, TOTAL,
        "1. Đặt vấn đề & Bài gốc",
        "Từ công trình Ronao & Cho (2016) đến 5 câu hỏi điều tra khoa học",
        "[1:00 - 2:30]\n"
        "- 01: Bối cảnh UCI HAR (30 người, 6 hoạt động, cửa sổ 2,56 giây @ 50Hz).\n"
        "- 02: Công trình nền tảng Ronao & Cho (2016): CNN+MLP 94,79%, tFFT+CNN 95,75%, HCF+SVM 94,61%.\n"
        "- 03: Phạm vi tái hiện một phần của nhóm & 5 câu hỏi nghiên cứu RQ1–RQ5, 4 giả thuyết H1–H4."
    )
    add_numbered_card(
        s2, 0.55, 1.38, 3.88, 5.42, "01",
        "Bài toán HAR & Dữ liệu",
        "• Nhận dạng 6 hoạt động: Đi bộ, Lên/Xuống cầu thang, Ngồi, Đứng, Nằm.\n\n"
        "• Bộ dữ liệu UCI HAR (Anguita et al., 2013): 30 người tham gia, smartphone đeo tại eo.\n\n"
        "• Cửa sổ trượt 128 mẫu (2,56 giây @ 50 Hz, chồng lấn 50%), 9 kênh tín hiệu cảm biến.\n\n"
        "• Thách thức lớn nhất: Khái quát hóa sang người chưa từng xuất hiện khi huấn luyện.",
        accent=TEAL_MAIN
    )
    add_numbered_card(
        s2, 4.72, 1.38, 3.88, 5.42, "02",
        "Công trình nền tảng (2016)",
        "• Ronao & Cho (2016) tiên phong dùng 1D CNN học đặc trưng phân cấp từ tín hiệu cảm biến.\n\n"
        "• Mốc công bố gốc (Bảng 5):\n"
        "  - CNN+MLP (6 kênh, SGD): 94,79%\n"
        "  - tFFT+CNN (miền tần số): 95,75%\n"
        "  - HCF+SVM (561 đặc trưng): 94,61%\n\n"
        "• Tái hiện một phần: Nhóm dùng 9 kênh có sẵn, CNN gọn (GAP + Adam) và công khai toàn bộ khác biệt.",
        accent=TEAL_DARK
    )
    add_numbered_card(
        s2, 8.89, 1.38, 3.89, 5.42, "03",
        "5 Câu hỏi & 4 Giả thuyết",
        "• RQ1: Vì sao 1D CNN phù hợp tín hiệu cảm biến?\n\n"
        "• RQ2 / H1: CNN-B vượt baseline lớp phổ biến trên người mới?\n\n"
        "• RQ3 / H2: Lỗi tập trung ở đâu? Vì sao nhầm Ngồi–Đứng?\n\n"
        "• RQ4 / H3: Sâu hơn (CNN-A→B→C) có thực sự tốt hơn?\n\n"
        "• RQ5 / H4: 1D CNN đứng ở đâu so với 561 đặc trưng thủ công (RF & RBF-SVM)?",
        accent=CORAL, fill_color=WHITE
    )

    # =========================================================================
    # SLIDE 3: SMARTPHONE IMU SENSOR SETUP (NEW VISUAL SLIDE!)
    # =========================================================================
    s_imu = prs.slides.add_slide(blank)
    add_chrome(
        s_imu, 3, TOTAL,
        "1. Thiết bị & Cảm biến (UCI HAR)",
        "Cận cảnh thiết bị thu thập tín hiệu: Smartphone đeo tại eo & cảm biến MEMS IMU 50 Hz",
        "[2:15 - 3:05] Thiết bị & Cảm biến:\n"
        "- Để mọi người dễ hình dung dữ liệu đến từ đâu: mỗi người tham gia đeo một chiếc smartphone cố định bên eo.\n"
        "- Bên trong điện thoại có chip MEMS IMU tích hợp hai cảm biến chính lấy mẫu 50 lần mỗi giây (50 Hz).\n"
        "- Mũi tên xanh là gia tốc kế 3 trục X, Y, Z — vừa đo lực chuyển động cơ thể, vừa bắt hướng trọng lực (từ đây UCI HAR tách thành 6 kênh: 3 kênh gia tốc tổng và 3 kênh gia tốc cơ thể).\n"
        "- Mũi tên cam xoay quanh các trục là con quay hồi chuyển 3 trục — đo tốc độ xoay (3 kênh vận tốc góc).\n"
        "- Ghép lại ta có đúng 9 kênh đầu vào. Nhìn hình này mọi người cũng sẽ dễ hiểu vì sao chút nữa Ngồi với Đứng lại dễ nhầm: khi đứng yên hay ngồi yên, chuyển động gần bằng 0, mô hình chỉ còn bám vào góc nghiêng trọng lực."
    )
    add_picture_card(s_imu, FIG_RPT / "smartphone_imu_setup.png", 0.55, 1.32, 12.23, 4.30)
    add_clean_card(
        s_imu, 0.55, 5.76, 5.95, 1.22,
        "Gia tốc kế 3 trục (Accelerometer — X, Y, Z)",
        "Đo gia tốc tuyến tính + thành phần trọng lực → UCI HAR cung cấp 6 kênh: 3 kênh gia tốc tổng (total_acc) & 3 kênh gia tốc cơ thể (body_acc).",
        accent=TEAL_MAIN, title_size=12.0, body_size=11.0
    )
    add_clean_card(
        s_imu, 6.80, 5.76, 5.98, 1.22,
        "Con quay hồi chuyển 3 trục (Gyroscope — X, Y, Z)",
        "Đo vận tốc góc xoay quanh 3 trục → 3 kênh vận tốc góc (body_gyro). Tổng cộng 9 kênh × 128 mẫu (2,56 giây @ 50 Hz).",
        accent=CORAL, fill_color=CORAL_SOFT, title_size=12.0, body_size=11.0
    )

    # =========================================================================
    # SLIDE 4: 4-NODE HORIZONTAL TIMELINE (Matching Row 4 Col 3!)
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    add_chrome(
        s3, 5, TOTAL,
        "2. Lộ trình điều tra khoa học",
        "4 chặng kiểm chứng chặt chẽ: Từ tái hiện khóa SHA-256 đến giải phẫu hộp đen",
        "[2:30 - 3:45]\n"
        "- Trình bày tổng quan mạch câu chuyện 4 bước để hội đồng nắm toàn cảnh trước khi đi vào chi tiết.\n"
        "- Nhấn mạnh: Protocol 1.0 (results/) bất biến; Protocol 2.0 (results_academic_v2/) độc lập hoàn toàn."
    )
    # Horizontal timeline track
    track = s3.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.4), Inches(2.08), Inches(10.5), Inches(0.06))
    track.fill.solid()
    track.fill.fore_color.rgb = TEAL_MAIN
    track.line.fill.background()

    milestones = [
        ("01", "Chặng 1", "Kiểm soát dữ liệu\n(Zero Leakage)",
         "• 30 người → chia tách tuyệt đối:\n  17 Fit-train | 4 Val | 9 Test\n• 9 kênh (128 × 9, 50 Hz)\n• Z-score chỉ fit trên Fit-train\n• Kiểm tra 0 người trùng nhau", TEAL_DARK),
        ("02", "Chặng 2", "Protocol 1.0 (E1–E2)\nKhóa SHA-256",
         "• Huấn luyện CNN-A / B / C × 3 seed\n• Chọn CNN-B theo Validation\n• Khóa protocol_lock.json\n• Chấm Test đúng 1 đợt duy nhất:\n  CNN-B đạt 91,53% | F1 0,9161", TEAL_MAIN),
        ("03", "Chặng 3", "Phát hiện 2 điểm mù\n& Đặt nghi vấn",
         "• 74–78% lỗi là Ngồi ↔ Đứng\n• Phân hóa theo người cực rộng:\n  ID 10: 71,88% vs ID 24: 99,91%\n• Khảo sát 5 nhóm cảm biến\n→ Lỗi do dữ liệu hay biểu diễn?", AMBER),
        ("04", "Chặng 4", "Protocol 2.0 (E3–E5)\nGiải phẫu & Phản biện",
         "• E5: t-SNE 128D & ECE (0,0318)\n  → Chồng lấn & Subject shift\n• E3: 561 HCF (RF 92,0%, SVM 95,4%)\n  → Cứu ID 10 lên 90,14%\n• E4a: McNemar & Wilcoxon", CORAL),
    ]
    xs = [0.55, 3.68, 6.81, 9.94]
    for x, (num, tag, mtitle, mbody, col) in zip(xs, milestones):
        add_pill(s3, x + 0.72, 1.38, 1.40, 0.30, tag.upper(), bg=TEAL_LIGHT, fg=col, size=9.5, bold=True)
        add_circle_badge(s3, x + 1.14, 1.80, 0.58, num, bg=col, fg=WHITE, size=14)
        add_clean_card(s3, x, 2.65, 2.84, 3.60, mtitle, mbody, accent=col, title_size=12.5, body_size=11.5)

    add_pill(s3, 1.25, 6.45, 10.83, 0.42,
             "Nguyên tắc bất biến: Mọi tệp trong results/ (Protocol 1.0) được giữ nguyên & xác minh bằng har_project verify (state = verified).",
             bg=TEAL_SOFT, fg=TEAL_DARK, size=11, bold=True, border=BORDER_MINT)

    # =========================================================================
    # SLIDE 4: ZERO LEAKAGE & PROTOCOL LOCK
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    add_chrome(
        s4, 5, TOTAL,
        "3. Kỷ luật chống rò rỉ dữ liệu",
        "Tách người tuyệt đối 17 / 4 / 9 và khóa SHA-256 trước khi chấm tập Test",
        "[3:45 - 5:15]\n"
        "- Vì cửa sổ trượt chồng lấn 50%, chia ngẫu nhiên sẽ gây rò rỉ dữ liệu nghiêm trọng.\n"
        "- Nhóm giữ nguyên 9 người Test chính thức, tách cố định 4 người Validation (ID 5, 11, 19, 26), còn lại 17 người Fit-train.\n"
        "- Mọi chuẩn hóa Z-score chỉ fit trên Fit-train; khóa protocol_lock.json trước khi chạy Test 1 lần."
    )
    add_picture_card(s4, FIG_RES / "class_distribution.png", 0.55, 1.35, 7.10, 4.70)
    add_textbox(s4, 0.55, 6.15, 7.10, 0.70,
                "Phân bố 6 lớp trên 3 tập hoàn toàn không trùng người tham gia:\n"
                "Fit-train: 17 người (5.982 cửa sổ)  •  Validation: 4 người (1.370)  •  Test: 9 người (2.947).",
                size=11.5, italic=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    add_clean_card(
        s4, 7.90, 1.35, 4.88, 2.55,
        "Vì sao phải tách theo người?",
        "• Cửa sổ trượt chồng lấn 50%: nếu chia ngẫu nhiên, nửa đầu cửa sổ ở train và nửa sau ở test → điểm 98–99% ảo.\n"
        "• Z-score (float64, σ ≥ 10⁻⁸) chỉ fit trên Fit-train rồi áp nguyên trạng lên Val và Test.",
        accent=TEAL_DARK, body_size=12.0
    )
    add_clean_card(
        s4, 7.90, 4.10, 4.88, 2.75,
        "Quy trình khóa protocol_lock.json",
        "1. Huấn luyện 9 lượt CHỈ trên Fit-train & Val.\n"
        "2. Chọn mô hình tốt nhất theo Val Macro-F1.\n"
        "3. Ghi SHA-256 toàn bộ dữ liệu, mã & 9 checkpoint.\n"
        "4. Chấm Test ĐÚNG 1 ĐỢT — chặn ghi đè bằng mã.\n"
        "5. Kiểm chứng độc lập không chạy lại suy luận.",
        accent=TEAL_MAIN, fill_color=TEAL_SOFT, body_size=12.0
    )

    # =========================================================================
    # SLIDE 5: HERO TEAL BANNER + 3 FLOATING CARDS (Matching Row 1 Col 3!)
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    add_chrome(
        s5, 6, TOTAL,
        "3. Thiết kế kiến trúc 1D CNN",
        "Ba kiến trúc tăng dần độ sâu (CNN-A / B / C) trên cùng giao thức huấn luyện",
        "[5:15 - 6:20]\n"
        "- Thiết kế 3 cấu hình độ sâu: CNN-A (1 lớp Conv), CNN-B (2 lớp Conv), CNN-C (3 lớp Conv).\n"
        "- Giữ cố định toàn bộ phần đầu ra (GAP → Dense 64 → Dropout 0.3 → Softmax 6), Adam 0.001, batch 64, 3 seed (42, 123, 2026)."
    )
    # Hero Teal Top Band
    hero = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(1.35), Inches(12.23), Inches(2.05))
    hero.adjustments[0] = 0.06
    hero.fill.solid()
    hero.fill.fore_color.rgb = TEAL_MAIN
    hero.line.fill.background()

    add_textbox(s5, 0.85, 1.52, 11.6, 0.42,
                "PHẦN PHÂN LOẠI & HUẤN LUYỆN DÙNG CHUNG CHO CẢ 3 KIẾN TRÚC",
                size=13.5, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_textbox(s5, 0.75, 2.02, 11.83, 0.48,
                "Input (128 × 9)  →  [ Conv1D + ReLU + MaxPool ]  →  GlobalAveragePooling1D  →  Dense 64  →  Dropout 0,3  →  Softmax 6",
                size=12.0, bold=True, color=RGBColor(0xE6, 0xFF, 0xFA), align=PP_ALIGN.CENTER)

    # 3 Floating White Cards overlapping the bottom of the hero band!
    arch_cards = [
        ("CNN-A", "7.494 tham số", "1 tầng tích chập\n\n• Conv1D (64, kernel 5)\n• MaxPooling1D (2)\n\nNhẹ nhất, tốc độ train nhanh (~29,4 giây/lượt trên CPU).", TEAL_DARK),
        ("CNN-B  ★ ĐƯỢC CHỌN", "36.294 tham số", "2 tầng tích chập\n\n• Conv1D (64, kernel 5)\n• MaxPooling1D (2)\n• Conv1D (128, kernel 3)\n\nĐạt Val Macro-F1 cao nhất (0,9535) → khóa trước test.", TEAL_MAIN),
        ("CNN-C", "85.574 tham số", "3 tầng tích chập\n\n• Conv1D (64, kernel 5)\n• MaxPooling1D (2)\n• Conv1D (128, k3) × 2\n\nGấp 2,4× tham số CNN-B, chậm gấp đôi (~71,8 giây/lượt).", CORAL),
    ]
    for idx, (name, params, desc, col) in enumerate(arch_cards):
        cx = 0.80 + idx * 4.02
        c = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(cx), Inches(2.75), Inches(3.72), Inches(3.35))
        c.adjustments[0] = 0.06
        c.fill.solid()
        c.fill.fore_color.rgb = WHITE
        c.line.color.rgb = col if idx == 1 else BORDER_MINT
        c.line.width = Pt(2.2 if idx == 1 else 1.2)

        add_pill(s5, cx + 0.25, 2.95, 3.22, 0.38, name, bg=col, fg=WHITE, size=12, bold=True)
        add_textbox(s5, cx + 0.20, 3.42, 3.32, 0.35, params, size=14, bold=True, color=TEAL_DARK, align=PP_ALIGN.CENTER)
        add_textbox(s5, cx + 0.22, 3.82, 3.28, 2.15, desc, size=12, color=TEXT_DARK, line_spacing=1.25)

    add_pill(s5, 0.80, 6.32, 11.73, 0.44,
             "Cấu hình chung: Adam (lr = 0,001)  •  Batch size = 64  •  Max 50 epochs  •  EarlyStopping (val_loss, patience 8)  •  3 seed: 42, 123, 2026",
             bg=TEAL_LIGHT, fg=TEAL_DARK, size=11, bold=True)

    # =========================================================================
    # SLIDE 6: E1 & E2 RESULTS — BIG KPI PILLARS + CHART (Matching Row 3 Col 2!)
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    add_chrome(
        s6, 7, TOTAL,
        "4. Kết quả chính (Protocol 1.0: E1–E2)",
        "CNN-B đạt 91,53% trên 2.947 cửa sổ test — tăng độ sâu không cải thiện có ý nghĩa",
        "[6:20 - 7:50]\n"
        "- CNN-B vượt xa baseline lớp phổ biến (18,22%) → hỗ trợ H1.\n"
        "- So sánh 3 độ sâu: CNN-B (91,53%) cao nhất, CNN-C (91,26%) nặng gấp 2,4 lần nhưng không tăng điểm.\n"
        "- Kiểm định McNemar (p = 1,00 và 0,27) & Wilcoxon (p = 0,50 và 0,31) khẳng định chênh lệch giữa CNN-A/B/C KHÔNG có ý nghĩa thống kê."
    )
    add_kpi_pillar(s6, 0.55, 1.35, 2.85, 1.55, "91,53%", "CNN-B Test Accuracy", "± 0,45 điểm % (3 seed)", filled=True, accent=TEAL_MAIN)
    add_kpi_pillar(s6, 3.60, 1.35, 2.85, 1.55, "0,9161", "CNN-B Test Macro-F1", "± 0,0046 (3 seed)", filled=True, accent=TEAL_DARK)
    add_kpi_pillar(s6, 6.65, 1.35, 2.85, 1.55, "18,22%", "Majority Baseline", "Luôn dự đoán Nằm (F1 0,0514)", filled=False, accent=TEXT_MUTED)
    add_kpi_pillar(s6, 9.70, 1.35, 3.08, 1.55, "p ≥ 0,27", "McNemar / Wilcoxon", "CNN-A/B/C không khác biệt thống kê", filled=False, accent=TEAL_MAIN)

    add_picture_card(s6, FIG_RPT / "model_comparison.png", 0.55, 3.12, 7.75, 3.80)
    add_clean_card(
        s6, 8.52, 3.12, 4.26, 3.80,
        "Điểm rút ra từ E1 & E2",
        "• CNN-A: 90,69% | F1 0,9082 | 29,4s\n"
        "• CNN-B: 91,53% | F1 0,9161 | 35,1s\n"
        "• CNN-C: 91,26% | F1 0,9127 | 71,8s\n\n"
        "• Kết luận H3: Thêm tầng tích chập thứ 3 làm gấp đôi thời gian nhưng không cải thiện kết quả.\n\n"
        "→ Câu hỏi mở: Con số >91% đang che giấu điểm mù nào bên dưới?",
        accent=TEAL_MAIN, body_size=12.2
    )

    # =========================================================================
    # SLIDE 7: LEARNING CURVES & VAL-TEST GAP
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    add_chrome(
        s7, 8, TOTAL,
        "4. Quá trình học & Khái quát hóa",
        "Early stopping chặn quá khớp — nhưng Validation (95,04%) vẫn cao hơn Test (91,53%)",
        "[7:50 - 9:00]\n"
        "- Train loss tiếp tục giảm sâu nhưng val_loss đảo chiều sớm → checkpoint tại epoch 2, 12, 8 giúp chặn overfitting.\n"
        "- Khoảng cách 3,51 điểm % giữa Validation (4 người) và Test (9 người) báo hiệu sự biến thiên lớn giữa các cá nhân."
    )
    add_picture_card(s7, FIG_RPT / "cnn_b_learning_curves.png", 0.55, 1.35, 7.55, 5.55)
    add_clean_card(
        s7, 8.35, 1.35, 4.43, 2.58,
        "Vai trò của Checkpoint theo val_loss",
        "• Loss trên Fit-train giảm liên tục nhưng loss trên Validation tăng về sau.\n"
        "• EarlyStopping (patience 8) khôi phục đúng trọng số tối ưu tại epoch 2 (seed 42), epoch 12 (seed 123) và epoch 8 (seed 2026).",
        accent=TEAL_DARK, body_size=12.2
    )
    add_clean_card(
        s7, 8.35, 4.15, 4.43, 2.75,
        "Tín hiệu cảnh báo: Chênh 3,51 điểm %",
        "• Accuracy Validation (4 người): 95,04%\n"
        "• Accuracy Test (9 người mới): 91,53%\n\n"
        "• Dù cùng tách khỏi Fit-train, hiệu quả trên 4 người validation chưa đại diện hoàn toàn cho 9 người mới → cần mổ xẻ theo hoạt động & theo người.",
        accent=CORAL, fill_color=CORAL_SOFT, body_size=12.2
    )

    # =========================================================================
    # SLIDE 8: BLIND SPOT #1 — SITTING VS STANDING (H2)
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    add_chrome(
        s8, 9, TOTAL,
        "5. Điểm mù #1 — Phân tích lỗi theo lớp",
        "3/4 toàn bộ lỗi của CNN-B dồn vào đúng một cặp: Ngồi ↔ Đứng",
        "[9:00 - 10:15]\n"
        "- Ma trận nhầm lẫn của lượt định trước CNN-B seed 42:\n"
        "- 4 hoạt động chuyển động + Nằm đạt Recall cực cao (93,8% – 99,9%).\n"
        "- Riêng Ngồi (76,7%) và Đứng (82,9%) chiếm 197/265 lỗi (74,3%); cả 3 seed chiếm 74,3%–78,4% tổng lỗi → Hỗ trợ mạnh H2."
    )
    add_picture_card(s8, FIG_RPT / "confusion_cnn_b_seed42.png", 0.55, 1.35, 8.20, 5.55)
    add_kpi_pillar(s8, 8.95, 1.35, 3.83, 1.48, "74,3% – 78,4%", "Tỷ trọng lỗi Ngồi ↔ Đứng", "197 / 190 / 189 lỗi hai chiều qua 3 seed", filled=True, accent=CORAL)
    add_clean_card(
        s8, 8.95, 3.03, 3.83, 3.87,
        "Recall từng lớp (TB 3 seed)",
        "• Nằm (LAYING): 99,94%\n"
        "• Đi bộ (WALKING): 98,45%\n"
        "• Xuống cầu thang: 98,33%\n"
        "• Lên cầu thang: 93,77%\n\n"
        "• Đứng (STANDING): 82,89%\n"
        "• Ngồi (SITTING): 76,71%\n\n"
        "→ Điểm tổng >91% che khuất điểm yếu rõ rệt ở tư thế tĩnh!",
        accent=CORAL, fill_color=CORAL_SOFT, body_size=12.0
    )

    # =========================================================================
    # SLIDE 9: BLIND SPOT #2 — SUBJECT ID 10 VS ID 24
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    add_chrome(
        s9, 10, TOTAL,
        "5. Điểm mù #2 — Khái quát hóa theo người",
        "Trung bình 91,53% che giấu sự sụt giảm mạnh ở người ID 10 (71,88%)",
        "[10:15 - 11:25]\n"
        "- Accuracy trên 9 người test dao động cực mạnh từ 71,88% (ID 10) đến 99,91% (ID 24).\n"
        "- Đặt câu hỏi điều tra dẫn sang Slide 10 & 12: ID 10 bị thấp là do dữ liệu gán nhãn sai, hay do không gian đặc trưng CNN-B bị dịch chuyển phân bố?"
    )
    add_picture_card(s9, FIG_RPT / "cnn_b_accuracy_by_subject.png", 0.55, 1.35, 7.80, 5.55)
    add_kpi_pillar(s9, 8.55, 1.35, 2.00, 1.48, "71,88%", "Thấp nhất", "Người ID 10", filled=True, accent=CORAL)
    add_kpi_pillar(s9, 10.75, 1.35, 2.03, 1.48, "99,91%", "Cao nhất", "Người ID 24", filled=True, accent=TEAL_MAIN)
    add_clean_card(
        s9, 8.55, 3.03, 4.23, 3.87,
        "Hai câu hỏi điều tra mở ra Protocol 2.0",
        "• Điểm trung bình cao KHÔNG bảo đảm chất lượng đồng đều cho từng cá nhân.\n\n"
        "1. Lỗi Ngồi–Đứng xảy ra ở lớp phân loại cuối hay đã chồng lấn ngay trong không gian đặc trưng 128 chiều?\n\n"
        "2. Người ID 10 tụt xuống 71,88% là do nhãn nhiễu hay do dịch chuyển phân bố (subject shift)?",
        accent=TEAL_DARK, fill_color=TEAL_SOFT, body_size=12.2
    )

    # =========================================================================
    # SLIDE 10: INSIDE THE BLACK BOX — t-SNE (E5)
    # =========================================================================
    s10 = prs.slides.add_slide(blank)
    add_chrome(
        s10, 11, TOTAL,
        "6. Giải phẫu hộp đen (Protocol 2.0 — E5)",
        "t-SNE 128 chiều: 4 ốc đảo sạch, vùng chồng lấn Ngồi–Đứng & Subject Shift ID 10",
        "[11:25 - 12:55]\n"
        "- Trích xuất embedding 128 chiều tại tầng GlobalAveragePooling1D của checkpoint CNN-B seed 42 đã khóa.\n"
        "- Khung (A): Đi bộ, Lên/Xuống cầu thang, Nằm tách thành 4 cụm cực sạch; Ngồi (hồng) và Đứng (vàng) hòa trộn trực tiếp.\n"
        "- Khung (B): ID 24 (xanh) nằm gọn tâm cụm, còn ID 10 (đỏ) trôi lệch ra rìa và rơi thẳng vào vùng giao Ngồi–Đứng."
    )
    add_picture_card(s10, FIG_V2 / "fig3_cnn_b_tsne_embeddings.png", 0.55, 1.30, 12.23, 4.55)
    add_clean_card(
        s10, 0.55, 5.98, 5.95, 1.00,
        "Khung (A) — Chồng lấn ngay trong đặc trưng học được",
        "Bộ lọc 1D CNN tách xuất sắc 4 lớp động & Nằm, nhưng chưa phân tách sạch Ngồi–Đứng trong không gian 128 chiều.",
        accent=TEAL_DARK, title_size=11.5, body_size=11.0
    )
    add_clean_card(
        s10, 6.80, 5.98, 5.98, 1.00,
        "Khung (B) — Bằng chứng Subject / Domain Shift",
        "ID 24 nằm đúng tâm mọi cụm; ID 10 trôi ra rìa và rơi đúng vùng giao Ngồi–Đứng → giải thích trực quan mức 71,88%.",
        accent=CORAL, fill_color=CORAL_SOFT, title_size=11.5, body_size=11.0
    )

    # =========================================================================
    # SLIDE 11: CALIBRATION & OVERCONFIDENT ERRORS (E5)
    # =========================================================================
    s11 = prs.slides.add_slide(blank)
    add_chrome(
        s11, 12, TOTAL,
        "6. Giải phẫu hộp đen (Protocol 2.0 — E5)",
        "Cảnh báo 'tự tin sai': 29%–47% lỗi Ngồi↔Đứng có độ tự tin Softmax ≥ 80%",
        "[12:55 - 14:00]\n"
        "- ECE trung bình 3 seed CNN-B = 0,0318 (seed 42: 0,0223; seed 123: 0,0413; seed 2026: 0,0317).\n"
        "- Dự đoán đúng có độ tự tin trung bình 93,9%–97,4%.\n"
        "- Khi NHẦM Ngồi↔Đứng, độ tự tin trung bình vẫn đạt 72,3%–77,8%, và 28,9%–46,8% lỗi có xác suất ≥ 80% → không thể chỉ đặt ngưỡng softmax để lọc bỏ lỗi."
    )
    add_picture_card(s11, FIG_V2 / "fig4_cnn_b_confidence_calibration.png", 0.55, 1.32, 8.20, 4.35)
    add_kpi_pillar(s11, 8.95, 1.32, 3.83, 1.32, "0,0318", "ECE trung bình (10 bins)", "Qua 3 seed CNN-B", filled=True, accent=TEAL_MAIN)
    add_kpi_pillar(s11, 8.95, 2.82, 3.83, 1.32, "72,3% – 77,8%", "Độ tự tin khi NHẦM", "Trên cặp Ngồi ↔ Đứng", filled=False, accent=CORAL)
    add_kpi_pillar(s11, 8.95, 4.32, 3.83, 1.35, "28,9% – 46,8%", "Lỗi tự tin ≥ 80%", "Overconfident errors", filled=True, accent=CORAL)

    add_pill(s11, 0.55, 5.95, 12.23, 0.85,
             "Hệ quả thực tế: Vì gần 1/3 đến 1/2 lỗi Ngồi↔Đứng có độ tự tin ≥ 80%, không thể chỉ dùng ngưỡng xác suất Softmax\n"
             "để lọc lỗi khi triển khai — cần cải thiện chính biểu diễn đầu vào hoặc kết hợp đặc trưng tư thế.",
             bg=TEAL_SOFT, fg=TEAL_DARK, size=11.5, bold=True, border=BORDER_MINT)

    # =========================================================================
    # SLIDE 12: PLOT TWIST — E3 & E4a (CNN vs 561 HCF + STATISTICAL TESTS)
    # =========================================================================
    s12 = prs.slides.add_slide(blank)
    add_chrome(
        s12, 13, TOTAL,
        "7. Bước ngoặt học thuật (Protocol 2.0 — E3 & E4a)",
        "Đối chiếu 561 đặc trưng thủ công (H4): CNN-B ngang Random Forest, thua RBF-SVM",
        "[14:00 - 15:35]\n"
        "- Plot twist đắt giá nhất bài: đặt CNN-B cạnh Random Forest & RBF-SVM (561 đặc trưng có sẵn) trên đúng cùng split 17/4/9.\n"
        "- CNN-B (91,53%) ngang ngửa Random Forest (92,03%, McNemar p=0,117, Wilcoxon p=1,00).\n"
        "- RBF-SVM (C=50, γ=0,001) đạt 95,35%, Macro-F1 0,9528, train chỉ 2,34s (McNemar p = 2,6e-14).\n"
        "- Nhưng ở mức cá nhân (N=9), Wilcoxon p = 0,25 vì trên 3/9 người (ID 12, 20, 24) CNN-B vẫn ngang hoặc cao hơn SVM!"
    )
    add_picture_card(s12, FIG_V2 / "fig1_cnn_vs_handcrafted.png", 0.55, 1.30, 12.23, 3.15)
    add_table(
        s12, 0.55, 4.60, 12.23, 2.28,
        headers=["Mô hình", "Đầu vào", "Test Accuracy", "Test Macro-F1", "Lỗi Ngồi↔Đứng", "Kiểm định vs CNN-B (McNemar / Wilcoxon)"],
        rows=[
            ["CNN-B (3 seed)", "9 kênh thô", "91,53% ± 0,45", "0,9161 ± 0,0046", "192,0", "Mốc đối chiếu"],
            ["Random Forest (3 seed)", "561 đặc trưng", "92,03% ± 0,18", "0,9187 ± 0,0018", "109,7", "p = 0,117  /  p = 1,000 (n.s.)"],
            ["RBF-SVM (C=50, γ=0,001)", "561 đặc trưng", "95,35%", "0,9528", "78,0", "p = 2,6×10⁻¹⁴  /  p = 0,250"],
        ],
        font_size=11.2,
        col_widths=[2.45, 1.60, 1.85, 1.85, 1.50, 2.98]
    )

    # =========================================================================
    # SLIDE 13: DYNAMIC VS STATIC & SENSOR STUDY
    # =========================================================================
    s13 = prs.slides.add_slide(blank)
    add_chrome(
        s13, 14, TOTAL,
        "7. Sự bổ trợ & Khảo sát cảm biến",
        "1D CNN thắng ở hoạt động động — 561 đặc trưng thắng ở tư thế tĩnh & cứu ID 10",
        "[15:35 - 17:05]\n"
        "- Giải mã cơ chế bổ trợ cực sắc:\n"
        "  • Hoạt động động: CNN-B đạt Recall Xuống cầu thang 98,33% > RBF-SVM (91,90%) > RF (87,70%) mà không cần thiết kế đặc trưng.\n"
        "  • Tư thế tĩnh: 561 HCF có sẵn góc trọng lực giúp RBF-SVM cắt 60% lỗi Ngồi↔Đứng (192 → 78) và kéo ID 10 từ 71,88% lên 90,14% (chứng minh nhãn ID 10 hoàn toàn nhất quán!).\n"
        "  • Khảo sát 5 nhóm cảm biến (validation): đủ 9 kênh cao nhất (0,9535); body_acc+gyro ít lỗi Ngồi–Đứng hơn (35,3) nhưng nhầm mạnh sang Nằm."
    )
    add_picture_card(s13, FIG_V2 / "fig2_error_comparison_sitting_standing.png", 0.55, 1.35, 7.65, 4.35)
    add_clean_card(
        s13, 8.40, 1.35, 4.38, 2.75,
        "Bổ trợ giữa Học sâu & Thủ công",
        "• Xuống cầu thang: CNN-B 98,33% > SVM 91,90% > RF 87,70%.\n"
        "• Ngồi / Đứng: SVM đạt 90,4% / 93,8% (cắt ~60% lỗi Ngồi↔Đứng).\n"
        "• Người ID 10: SVM nhảy vọt 71,88% → 90,14% (+18,3 điểm %)\n"
        "  → Xác nhận nhãn ID 10 nhất quán!",
        accent=CORAL, fill_color=CORAL_SOFT, body_size=11.8
    )
    add_clean_card(
        s13, 8.40, 4.28, 4.38, 2.58,
        "Khảo sát 5 nhóm cảm biến (Validation)",
        "• Đủ 9 kênh (all_9): Macro-F1 cao nhất 0,9535.\n"
        "• Chỉ gia tốc tổng (3 kênh): 0,9162; chỉ con quay: 0,7696.\n"
        "• Phản ví dụ: body_acc+gyro ít lỗi Ngồi–Đứng hơn (35,3 vs 50,3) nhưng nhầm Ngồi→Nằm (41,7 vs 10,3).",
        accent=TEAL_MAIN, fill_color=TEAL_SOFT, body_size=11.8
    )
    add_textbox(s13, 0.55, 5.82, 7.65, 1.05,
                "Kết luận cơ chế: Trên tập dữ liệu nhỏ (17 người train), đặc trưng hình học trọng lực trong 561 HCF giúp SVM tách tư thế tĩnh tốt hơn; "
                "còn 1D CNN học trực tiếp từ chuỗi thô lại vượt trội ở các hoạt động chuyển động theo thời gian.",
                size=11.5, italic=True, color=TEAL_DARK)

    # =========================================================================
    # SLIDE 14: THREATS TO VALIDITY & HYPOTHESES SUMMARY (H1-H4)
    # =========================================================================
    s14 = prs.slides.add_slide(blank)
    add_chrome(
        s14, 15, TOTAL,
        "8. Phản biện & Tổng kết giả thuyết",
        "Threats to Validity (4 trụ cột) và kết luận trung thực cho H1–H4",
        "[17:05 - 19:00]\n"
        "- Trình bày 4 trụ cột Threats to Validity (Internal, Construct, Conclusion, External) — cực ghi điểm học thuật môn PPNCKH.\n"
        "- Chốt gọn 4 giả thuyết H1–H4 và 3 hướng phát triển tiếp theo (GroupKFold CV, tFFT+CNN / CNN-LSTM, kiểm chứng thiết bị thật)."
    )
    # Top row: 4 compact Threat cards
    threats = [
        ("Internal Validity", "Tách người 17/4/9, chuẩn hóa fit-train, khóa SHA-256 trước test; giữ bất biến Protocol 1.0.", TEAL_MAIN),
        ("Construct Validity", "Tăng tầng CNN đổi cả tham số & receptive field; cửa sổ chồng lấn 50% ảnh hưởng McNemar.", TEAL_DARK),
        ("Conclusion Validity", "N = 9 người test (Wilcoxon min p ≈ 0,0039, power thấp); 3 seed chỉ đo biến động khởi tạo.", AMBER),
        ("External Validity", "1 dataset (30 người, đeo tại eo); chưa thử túi quần, smartwatch hay đo pin/độ trễ.", CORAL),
    ]
    for i, (t_title, t_body, t_col) in enumerate(threats):
        add_clean_card(s14, 0.55 + i * 3.10, 1.30, 2.93, 1.95, t_title, t_body, accent=t_col, title_size=12, body_size=10.8)

    # Bottom: Hypotheses summary table
    add_table(
        s14, 0.55, 3.45, 12.23, 2.55,
        headers=["Giả thuyết", "Bằng chứng thực nghiệm", "Kết luận học thuật"],
        rows=[
            ["H1. CNN-B > Majority Baseline", "91,53% / F1 0,9161 vs 18,22% / 0,0514", "Được hỗ trợ rõ ràng trên 9 người mới"],
            ["H2. Ngồi–Đứng nhầm nhiều nhất", "74,3–78,4% tổng lỗi; chồng lấn rõ trên t-SNE", "Được hỗ trợ mạnh bởi ma trận nhầm lẫn & đặc trưng"],
            ["H3. Kết quả đổi theo độ sâu", "CNN-B 91,53% > C 91,26% > A 90,69% (p ≥ 0,27)", "Khác biệt mô tả & chi phí, chưa có ý nghĩa thống kê"],
            ["H4. CNN cạnh tranh với SVM", "CNN-B ≈ RF (92,03%); thua RBF-SVM (95,35%)", "CNN thắng hoạt động động; HCF+SVM thắng tư thế tĩnh"],
        ],
        font_size=11.2,
        col_widths=[3.05, 4.18, 5.00]
    )
    add_pill(s14, 0.55, 6.22, 12.23, 0.52,
             "Hướng đi tiếp: Đánh giá chéo GroupKFold trên 30 người  •  Kết hợp tFFT + CNN / CNN–LSTM  •  Thử nghiệm thực địa trên điện thoại thật.",
             bg=TEAL_SOFT, fg=TEAL_DARK, size=11.0, bold=True, border=BORDER_MINT)

    # =========================================================================
    # SLIDE 15: AIRY CLOSING SLIDE (Matching reference Thank-You Slide!)
    # =========================================================================
    s15 = prs.slides.add_slide(blank)
    set_bg(s15, WHITE)
    add_decor_blobs(s15, cover_mode=True)

    top_e = s15.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.10))
    top_e.fill.solid()
    top_e.fill.fore_color.rgb = TEAL_MAIN
    top_e.line.fill.background()

    add_textbox(s15, 1.0, 1.35, 11.33, 0.40,
                "TRƯỜNG ĐẠI HỌC SÀI GÒN  •  KHOA TOÁN - ỨNG DỤNG",
                size=13, bold=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    add_textbox(s15, 1.0, 2.35, 11.33, 1.00, "XIN CẢM ƠN", size=44, bold=True, color=TEAL_MAIN, align=PP_ALIGN.CENTER)
    add_textbox(s15, 1.0, 3.30, 11.33, 0.80, "ĐÃ LẮNG NGHE", size=34, bold=True, color=TEAL_DARK, align=PP_ALIGN.CENTER)

    add_textbox(s15, 1.8, 4.45, 9.73, 0.85,
                "Kính mời Quý Thầy Cô đặt câu hỏi phản biện.\n"
                "Toàn bộ mã nguồn, unit test và dấu kiểm tra SHA-256 sẵn sàng tái kiểm chứng độc lập.",
                size=14.5, italic=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    add_pill(s15, 4.15, 5.65, 5.03, 0.48,
             "Sẵn sàng Q&A  |  HAR 1D CNN — 2026",
             bg=TEAL_LIGHT, fg=TEAL_DARK, size=12, bold=True, border=TEAL_MAIN)

    s15.notes_slide.notes_text_frame.text = (
        "[19:00 - 20:00] Kết thúc & Chuẩn bị Q&A:\n"
        "- Cảm ơn hội đồng và mời đặt câu hỏi.\n"
        "- Ghi nhớ 4 câu Q&A trọng tâm trong docs/research/presentation_story_20min.md:\n"
        "  1. Tại sao RBF-SVM (95,35%) cao hơn CNN-B (91,53%)? → Tập nhỏ 17 người, 561 HCF có sẵn góc trọng lực; CNN thắng ở hoạt động động.\n"
        "  2. Tại sao McNemar p=2,6e-14 mà Wilcoxon p=0,25? → Cửa sổ chồng lấn 50% + N=9 người (trên ID 12, 20, 24 CNN-B ≥ SVM).\n"
        "  3. Protocol 2.0 có rò rỉ dữ liệu không? → Không, Protocol 1.0 bất biến (verified), SVM/RF chọn siêu tham số chỉ trên validation.\n"
        "  4. Tại sao biết ID 10 bị domain shift chứ không phải sai nhãn? → Chính ID 10 nhảy từ 71,88% lên 90,14% khi dùng RBF-SVM."
    )

    OUT_PPTX.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT_PPTX))
    print(f"Saved 15-slide Mint-Teal presentation to {OUT_PPTX}")


if __name__ == "__main__":
    main()
