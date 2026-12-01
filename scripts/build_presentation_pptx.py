"""Build a 16-slide, 20-minute Mint-Teal PowerPoint deck written in clear, everyday Vietnamese.

Designed so even non-technical listeners immediately understand every slide, while keeping
all exact verified numbers from Protocol 1.0, Sensor Study, and Protocol 2.0 intact.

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
FIG_SWD = ROOT / "report" / "figures_swd"
FIG_RES = ROOT / "results" / "figures"
FIG_V2 = ROOT / "results_academic_v2" / "figures"

# Mint-Teal Modern Palette
TEAL_MAIN = RGBColor(0x0E, 0x9F, 0x9A)
TEAL_DARK = RGBColor(0x0A, 0x5C, 0x63)
TEAL_LIGHT = RGBColor(0xD5, 0xF5, 0xF2)
TEAL_SOFT = RGBColor(0xEA, 0xFA, 0xF8)
BG_CANVAS = RGBColor(0xF4, 0xFC, 0xFB)
GHOST_NUM = RGBColor(0xC6, 0xEC, 0xE8)
CORAL = RGBColor(0xD9, 0x47, 0x01)
CORAL_SOFT = RGBColor(0xFF, 0xF4, 0xED)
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

    add_textbox(slide, left + width - 1.15, top + 0.08, 1.0, 0.72, num_str, size=34, bold=True, color=GHOST_NUM, align=PP_ALIGN.RIGHT)
    add_circle_badge(slide, left + 0.22, top + 0.20, 0.50, num_str, bg=accent, fg=WHITE, size=13)
    add_textbox(slide, left + 0.22, top + 0.82, width - 0.44, 0.55, title, size=14.5, bold=True, color=TEAL_DARK)
    add_textbox(slide, left + 0.22, top + 1.38, width - 0.44, height - 1.52, body, size=12.5, color=TEXT_DARK, line_spacing=1.28)


def add_clean_card(slide, left, top, width, height, title, body, accent=TEAL_MAIN, fill_color=WHITE, title_size=13.5, body_size=12.2):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.adjustments[0] = 0.05
    card.fill.solid()
    card.fill.fore_color.rgb = fill_color
    card.line.color.rgb = BORDER_MINT if accent != CORAL else RGBColor(0xFD, 0xBA, 0x74)
    card.line.width = Pt(1.2)

    bar = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left + 0.14), Inches(top + 0.16), Inches(0.08), Inches(0.32))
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

    def fmt_cell(cell, text, is_hdr=False, bold=False, align=PP_ALIGN.CENTER, bg=None):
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
        r.font.color.rgb = WHITE if is_hdr else TEXT_DARK

    for ci, h in enumerate(headers):
        fmt_cell(tbl.cell(0, ci), h, is_hdr=True, bg=TEAL_DARK)
    for ri, rdata in enumerate(rows):
        row_bg = WHITE if ri % 2 == 0 else TEAL_SOFT
        is_hl = False
        if "SVM" in str(rdata[0]):
            row_bg = CORAL_SOFT
            is_hl = True
        elif "CNN-B" in str(rdata[0]):
            row_bg = TEAL_LIGHT
            is_hl = True
        for ci, val in enumerate(rdata):
            al = PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER
            fmt_cell(tbl.cell(ri + 1, ci), val, bold=is_hl and ci in (0, 2, 3), align=al, bg=row_bg)
    return tbl_shape


def add_chrome(slide, slide_num, total, badge, title, notes_text):
    set_bg(slide, BG_CANVAS)
    add_decor_blobs(slide, cover_mode=False)

    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.08))
    bar.fill.solid()
    bar.fill.fore_color.rgb = TEAL_MAIN
    bar.line.fill.background()

    add_pill(slide, 0.55, 0.22, 4.75, 0.30, badge.upper(), bg=TEAL_LIGHT, fg=TEAL_DARK, size=9.5, bold=True)
    add_textbox(slide, 0.55, 0.56, 12.23, 0.58, title, size=20.5, bold=True, color=TEAL_DARK)

    add_textbox(slide, 0.55, 7.12, 9.5, 0.28,
                "Khoa Toán - Ứng dụng • Trường Đại học Sài Gòn  |  Nhận biết hoạt động con người từ điện thoại",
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
    # SLIDE 1: COVER
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, WHITE)
    add_decor_blobs(s1, cover_mode=True)

    top_s = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.10))
    top_s.fill.solid()
    top_s.fill.fore_color.rgb = TEAL_MAIN
    top_s.line.fill.background()

    add_textbox(s1, 1.0, 0.95, 11.33, 0.38, "TRƯỜNG ĐẠI HỌC SÀI GÒN", size=14, bold=True, color=TEAL_MAIN, align=PP_ALIGN.CENTER)
    add_textbox(s1, 1.0, 1.32, 11.33, 0.35, "KHOA TOÁN - ỨNG DỤNG  •  PHƯƠNG PHÁP NGHIÊN CỨU KHOA HỌC TRONG KHOA HỌC DỮ LIỆU",
                size=11.5, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    add_textbox(s1, 0.8, 2.05, 11.73, 1.05, "ĐIỆN THOẠI CÓ ĐOÁN ĐƯỢC", size=38, bold=True, color=TEAL_MAIN, align=PP_ALIGN.CENTER)
    add_textbox(s1, 0.8, 3.00, 11.73, 0.72, "BẠN ĐANG LÀM GÌ KHÔNG?", size=30, bold=True, color=TEAL_DARK, align=PP_ALIGN.CENTER)

    add_textbox(s1, 1.5, 3.92, 10.33, 0.85,
                "Thử dạy mạng AI 1D CNN đọc tín hiệu cảm biến (theo Ronao & Cho, 2016):\nChỗ nào máy làm rất tốt, chỗ nào hay đoán nhầm, và vì sao lại như thế?",
                size=15, italic=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    add_pill(s1, 3.65, 5.25, 6.03, 0.52,
             "Trình bày  |  Nhóm nghiên cứu Khoa học Dữ liệu — 2026",
             bg=WHITE, fg=TEAL_DARK, size=12.5, bold=True, border=TEAL_MAIN)

    add_textbox(s1, 1.5, 6.20, 10.33, 0.45,
                "SV thực hiện: [Họ tên thành viên]   •   GVHD: [Học hàm, học vị. Họ tên GVHD]",
                size=11.5, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    s1.notes_slide.notes_text_frame.text = (
        "[0:00 - 1:00] Mở đầu gần gũi:\n"
        "- Xin chào quý Thầy Cô và các bạn. Hầu như ai ở đây cũng có một chiếc điện thoại bên người.\n"
        "- Bên trong điện thoại luôn có sẵn cảm biến đo chuyển động và độ nghiêng. Câu hỏi rất đời thường là: chỉ cần nhìn vào tín hiệu rung lắc đó, liệu một mô hình AI gọn nhẹ có đoán được mình đang đi bộ, leo cầu thang, ngồi hay nằm — kể cả trên NGƯỜI HOÀN TOÀN MỚI không?\n"
        "- Hôm nay nhóm không chỉ mang lên vài con số đẹp, mà kể lại thật thà chuyện gì xảy ra khi bắt tay vào làm."
    )

    # =========================================================================
    # SLIDE 2: 3 NUMBERED CARDS
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    add_chrome(
        s2, 2, TOTAL,
        "1. Câu chuyện bắt đầu từ đâu?",
        "Từ bài báo gốc năm 2016 đến 5 câu hỏi rất thực tế của nhóm",
        "[1:00 - 2:15]\n"
        "- Nhóm dùng bộ dữ liệu công khai UCI HAR: 30 người đeo điện thoại bên eo và thực hiện 6 hoạt động hằng ngày.\n"
        "- Bài báo gốc của Ronao & Cho (2016) cho thấy AI (1D CNN) có thể tự nhìn sóng tín hiệu mà đoán đúng tới 94,8%–95,8%.\n"
        "- Nói thật ngay từ đầu: nhóm không sao chép y hệt bản gốc mà dựng một phiên bản gọn nhẹ hơn, để tự kiểm tra 5 câu hỏi: máy làm tốt tới đâu, hay sai chỗ nào, làm phức tạp hơn có tốt hơn không, và so với cách làm truyền thống thì sao?"
    )
    add_numbered_card(
        s2, 0.55, 1.38, 3.88, 5.42, "01",
        "Bài toán hằng ngày",
        "• 6 hoạt động: Đi bộ, Lên/Xuống cầu thang, Ngồi, Đứng, Nằm.\n\n"
        "• Dữ liệu UCI HAR: 30 người, mỗi đoạn đo 2,56 giây.\n\n"
        "• Cái khó: Phải đoán đúng cả trên người hoàn toàn mới.",
        accent=TEAL_MAIN
    )
    add_numbered_card(
        s2, 4.72, 1.38, 3.88, 5.42, "02",
        "Bài báo gốc (2016)",
        "• Ronao & Cho dùng 1D CNN tự học dấu hiệu chuyển động.\n\n"
        "• Mốc công bố gốc:\n"
        "  - CNN lớn: 94,79%\n"
        "  - Thêm tần số (tFFT): 95,75%\n"
        "  - SVM truyền thống: 94,61%\n\n"
        "• Nhóm dựng bản gọn hơn, không cố ép điểm.",
        accent=TEAL_DARK
    )
    add_numbered_card(
        s2, 8.89, 1.38, 3.89, 5.42, "03",
        "5 Câu hỏi cần trả lời",
        "1. Vì sao 1D CNN hợp tín hiệu cảm biến?\n\n"
        "2. Có thắng mốc đoán bừa trên người mới?\n\n"
        "3. Máy hay nhầm việc nào nhất?\n\n"
        "4. Làm mạng nặng hơn có giỏi hơn?\n\n"
        "5. So với 561 chỉ số tính sẵn thì sao?",
        accent=CORAL
    )

    # =========================================================================
    # SLIDE 3: SMARTPHONE IMU SENSOR SETUP
    # =========================================================================
    s3_imu = prs.slides.add_slide(blank)
    add_chrome(
        s3_imu, 3, TOTAL,
        "1. Thiết bị thu tín hiệu trông ra sao?",
        "Mỗi người đeo điện thoại bên eo — 2 cảm biến ghi lại 50 lần mỗi giây",
        "[2:15 - 3:05]\n"
        "- Để mọi người không học chuyên ngành cũng hình dung được ngay: mỗi người tham gia đeo một chiếc điện thoại cố định bên eo.\n"
        "- Bên trong có 2 cảm biến tí hon đo 50 lần mỗi giây:\n"
        "  • Mũi tên xanh là Gia tốc kế: đo độ rung lắc tới-lui, trái-phải, lên-xuống và cả lực hút trái đất (giúp biết điện thoại đang đứng hay nằm ngang).\n"
        "  • Mũi tên cam xoay vòng là Con quay hồi chuyển: đo xem cơ thể đang xoay hay nghiêng nhanh cỡ nào.\n"
        "- Nhìn hình này mọi người sẽ dễ hiểu luôn chuyện sắp xảy ra: khi ngồi yên hay đứng yên, người không rung lắc mấy, điện thoại gần như chỉ dựa vào góc nghiêng."
    )
    add_picture_card(s3_imu, FIG_RPT / "smartphone_imu_setup.png", 0.55, 1.32, 12.23, 4.30)
    add_clean_card(
        s3_imu, 0.55, 5.76, 5.95, 1.22,
        "Gia tốc kế 3 chiều (Mũi tên xanh: X, Y, Z)",
        "Đo độ rung lắc khi di chuyển + hướng lực hút trái đất (trọng lực). Bộ dữ liệu tách thành 6 dòng số đo: 3 dòng tổng & 3 dòng riêng chuyển động.",
        accent=TEAL_MAIN, title_size=12.0, body_size=11.0
    )
    add_clean_card(
        s3_imu, 6.80, 5.76, 5.98, 1.22,
        "Con quay hồi chuyển 3 chiều (Mũi tên cam)",
        "Đo tốc độ xoay, nghiêng của cơ thể quanh 3 trục (3 dòng số đo). Ghép chung ta có 9 dòng tín hiệu ghi 50 lần/giây.",
        accent=CORAL, fill_color=CORAL_SOFT, title_size=12.0, body_size=11.0
    )

    # =========================================================================
    # SLIDE 4: 4-NODE HORIZONTAL TIMELINE
    # =========================================================================
    s4_tl = prs.slides.add_slide(blank)
    add_chrome(
        s4_tl, 4, TOTAL,
        "2. Nhóm đã làm những gì?",
        "4 chặng làm việc rõ ràng: Từ giữ đề thi sạch đến soi tận bên trong máy",
        "[3:05 - 4:10]\n"
        "- Toàn bộ câu chuyện hôm nay đi qua đúng 4 chặng.\n"
        "- Chặng 1: Chia dữ liệu công bằng để máy không thể gian lận hay 'học tủ'.\n"
        "- Chặng 2: Dạy 3 phiên bản AI từ đơn giản đến phức tạp, niêm phong lại rồi mới cho thi thật 1 lần.\n"
        "- Chặng 3: Điểm trung bình nhìn tưởng ổn (91,5%), nhưng mở chi tiết ra thì lộ 2 điểm yếu rất rõ.\n"
        "- Chặng 4: Mở 'hộp đen' xem bên trong máy đang nhìn thấy gì, rồi đặt so sánh sòng phẳng với các thuật toán truyền thống."
    )
    track = s4_tl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.4), Inches(2.08), Inches(10.5), Inches(0.06))
    track.fill.solid()
    track.fill.fore_color.rgb = TEAL_MAIN
    track.line.fill.background()

    milestones = [
        ("01", "Chặng 1", "Chia dữ liệu công bằng\n(Không học tủ)",
         "• 30 người tách riêng hoàn toàn:\n  17 người dạy máy\n  4 người chọn máy\n  9 người để thi thật\n• Không dùng chung người giữa các tập", TEAL_DARK),
        ("02", "Chặng 2", "Dạy 3 mức AI\n& Niêm phong đề thi",
         "• Thử 3 mạng CNN (nhẹ → nặng)\n• Chọn CNN-B trước khi thi thật\n• Niêm phong mã kiểm chứng\n• Thi thật đúng 1 lần:\n  Đoán đúng 91,53%", TEAL_MAIN),
        ("03", "Chặng 3", "Lộ ra 2 điểm yếu\n& Đặt câu hỏi",
         "• 3/4 lỗi rơi vào Ngồi ↔ Đứng\n• Người ID 24 đúng 99,9%,\n  nhưng người ID 10 chỉ 71,9%\n• Thử bỏ bớt từng cảm biến\n→ Do dữ liệu lỗi hay do máy?", AMBER),
        ("04", "Chặng 4", "Soi bên trong máy\n& Đọ sức truyền thống",
         "• Vẽ bản đồ 'góc nhìn của máy'\n• Đo xem máy có 'tự tin sai' không\n• Đọ với Random Forest & SVM\n  (SVM đạt 95,35%, kéo ID 10 lên 90%)\n• Kiểm tra độ chắc chắn số liệu", CORAL),
    ]
    xs = [0.55, 3.68, 6.81, 9.94]
    for x, (num, tag, mtitle, mbody, col) in zip(xs, milestones):
        add_pill(s4_tl, x + 0.72, 1.38, 1.40, 0.30, tag.upper(), bg=TEAL_LIGHT, fg=col, size=9.5, bold=True)
        add_circle_badge(s4_tl, x + 1.14, 1.80, 0.58, num, bg=col, fg=WHITE, size=14)
        add_clean_card(s4_tl, x, 2.65, 2.84, 3.60, mtitle, mbody, accent=col, title_size=12.5, body_size=11.5)

    add_pill(s4_tl, 1.15, 6.45, 11.03, 0.42,
             "Nguyên tắc giữ suốt bài: Kết quả thi lần đầu được niêm phong nguyên vẹn; mọi phần kiểm tra sâu chạy ra thư mục riêng.",
             bg=TEAL_SOFT, fg=TEAL_DARK, size=11, bold=True, border=BORDER_MINT)

    # =========================================================================
    # SLIDE 5: FAIR SPLIT & ANTI-CHEATING
    # =========================================================================
    s5_split = prs.slides.add_slide(blank)
    add_chrome(
        s5_split, 5, TOTAL,
        "3. Làm sao để máy không 'gian lận'?",
        "Tách riêng hoàn toàn 17 người dạy – 4 người chọn – 9 người thi thật",
        "[4:10 - 5:30]\n"
        "- Nghe hơi buồn cười nhưng AI rất dễ 'học tủ' nếu mình chia dữ liệu không khéo. Các đoạn đo 2,56 giây nối đuôi và chồng lên nhau một nửa. Nếu trộn lẫn rồi chia ngẫu nhiên, máy học nửa đầu rồi thi nửa sau thì điểm dễ lên 98–99% nhưng là điểm ảo.\n"
        "- Vì vậy nhóm tách cứng theo từng người: 17 người để dạy máy, 4 người để chọn phiên bản tốt nhất, và 9 người giữ kín hoàn toàn đến phút chót mới chấm điểm.\n"
        "- Trước khi chấm 9 người thi thật, toàn bộ bài làm được niêm phong bằng mã kiểm chứng (SHA-256) để không ai chỉnh sửa ăn gian được."
    )
    add_picture_card(s5_split, FIG_SWD / "swd_01_class_distribution.png", 0.55, 1.35, 7.10, 4.70)
    add_textbox(s5_split, 0.55, 6.15, 7.10, 0.70,
                "Số đoạn đo của 6 hoạt động ở 3 nhóm người hoàn toàn khác nhau:\n"
                "Dạy máy: 17 người (5.982 đoạn)  •  Chọn máy: 4 người (1.370)  •  Thi thật: 9 người (2.947).",
                size=11.5, italic=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    add_clean_card(
        s5_split, 7.90, 1.35, 4.88, 2.55,
        "Vì sao không trộn lẫn rồi chia ngẫu nhiên?",
        "• Các đoạn đo chồng lên nhau 50%: trộn lẫn nghĩa là máy đã nhìn thấy một nửa câu trả lời từ lúc học → điểm 98–99% ảo.\n"
        "• Mọi bước đưa số liệu về cùng thang đo cũng chỉ tính trên 17 người dạy máy.",
        accent=TEAL_DARK, body_size=12.0
    )
    add_clean_card(
        s5_split, 7.90, 4.10, 4.88, 2.75,
        "Quy trình niêm phong trước khi chấm điểm",
        "1. Dạy máy chỉ dùng 17 người học & 4 người chọn.\n"
        "2. Chọn ra phiên bản tốt nhất trước khi mở đề thi.\n"
        "3. Niêm phong dữ liệu, mã nguồn & kết quả bằng mã khóa.\n"
        "4. Chấm 9 người thi thật ĐÚNG 1 LẦN duy nhất.\n"
        "5. Ai cũng có thể chạy lệnh kiểm tra lại tính trung thực.",
        accent=TEAL_MAIN, fill_color=TEAL_SOFT, body_size=12.0
    )

    # =========================================================================
    # SLIDE 6: 3 CNN ARCHITECTURES (HERO BANNER + 3 FLOATING CARDS)
    # =========================================================================
    s6_arch = prs.slides.add_slide(blank)
    add_chrome(
        s6_arch, 6, TOTAL,
        "3. Ba phiên bản AI nhóm đem ra thử",
        "Thử 3 độ phức tạp (nhẹ → vừa → nặng) xem làm càng dày có càng giỏi không",
        "[5:30 - 6:30]\n"
        "- Mạng 1D CNN hoạt động khá dễ hiểu: nó trượt các 'kính lúp' dọc theo sóng tín hiệu để tự tìm nhịp bước chân hay độ nghiêng.\n"
        "- Nhóm thử 3 phiên bản từ nhẹ đến nặng: CNN-A chỉ 1 lớp (~7.500 tham số), CNN-B 2 lớp (~36.000 tham số), và CNN-C 3 lớp (~85.500 tham số).\n"
        "- Cả 3 đều được dạy công bằng như nhau, chạy lặp lại 3 lần (3 lượt gieo ngẫu nhiên) để tránh chuyện ăn may 1 lần. Trước khi thi thật, CNN-B đạt điểm cao nhất trên nhóm 4 người chọn nên được chọn làm đại diện."
    )
    hero = s6_arch.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(1.35), Inches(12.23), Inches(2.05))
    hero.adjustments[0] = 0.06
    hero.fill.solid()
    hero.fill.fore_color.rgb = TEAL_MAIN
    hero.line.fill.background()

    add_textbox(s6_arch, 0.85, 1.52, 11.6, 0.42,
                "CÁCH MẠNG AI ĐỌC TÍN HIỆU TỪ ĐẦU ĐẾN CUỐI (DÙNG CHUNG CHO CẢ 3 BẢN)",
                size=13.5, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_textbox(s6_arch, 0.75, 2.02, 11.83, 0.48,
                "9 dòng tín hiệu (2,56 giây)  →  [ 1–3 tầng tìm mẫu sóng ]  →  Tóm gọn thông tin  →  Tránh học vẹt  →  Đoán 1 trong 6 hoạt động",
                size=12.0, bold=True, color=RGBColor(0xE6, 0xFF, 0xFA), align=PP_ALIGN.CENTER)

    arch_cards = [
        ("CNN-A (Bản nhẹ)", "~7.500 tham số", "1 tầng tìm mẫu sóng\n\n• Cấu trúc đơn giản nhất\n• Học nhanh (~29 giây / lượt)\n\nDùng làm mốc xem mạng thật gọn làm được tới đâu.", TEAL_DARK),
        ("CNN-B  ★ ĐƯỢC CHỌN", "~36.300 tham số", "2 tầng tìm mẫu sóng\n\n• Cân bằng giữa tốc độ và độ tinh\n• Học khoảng ~35 giây / lượt\n\nĐạt điểm cao nhất trên 4 người chọn → khóa trước khi thi thật.", TEAL_MAIN),
        ("CNN-C (Bản nặng)", "~85.600 tham số", "3 tầng tìm mẫu sóng\n\n• Nặng gấp 2,4 lần CNN-B\n• Học lâu gấp đôi (~72 giây / lượt)\n\nThử xem tăng độ phức tạp có giúp đoán đúng hơn không.", CORAL),
    ]
    for idx, (name, params, desc, col) in enumerate(arch_cards):
        cx = 0.80 + idx * 4.02
        c = s6_arch.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(cx), Inches(2.75), Inches(3.72), Inches(3.35))
        c.adjustments[0] = 0.06
        c.fill.solid()
        c.fill.fore_color.rgb = WHITE
        c.line.color.rgb = col if idx == 1 else BORDER_MINT
        c.line.width = Pt(2.2 if idx == 1 else 1.2)

        add_pill(s6_arch, cx + 0.25, 2.95, 3.22, 0.38, name, bg=col, fg=WHITE, size=12, bold=True)
        add_textbox(s6_arch, cx + 0.20, 3.42, 3.32, 0.35, params, size=14, bold=True, color=TEAL_DARK, align=PP_ALIGN.CENTER)
        add_textbox(s6_arch, cx + 0.22, 3.82, 3.28, 2.15, desc, size=12, color=TEXT_DARK, line_spacing=1.25)

    add_pill(s6_arch, 0.80, 6.32, 11.73, 0.44,
             "Chạy công bằng trên cùng máy tính CPU: Mỗi bản dạy lặp lại 3 lần (3 lượt khởi tạo khác nhau) và tự dừng sớm khi hết tiến bộ.",
             bg=TEAL_LIGHT, fg=TEAL_DARK, size=11, bold=True)

    # =========================================================================
    # SLIDE 7: E1 & E2 RESULTS
    # =========================================================================
    s7_res = prs.slides.add_slide(blank)
    add_chrome(
        s7_res, 7, TOTAL,
        "4. Kết quả thi thật lần đầu",
        "CNN-B đoán đúng 91,53% trên 9 người mới — bản nặng hơn (CNN-C) không giỏi hơn",
        "[6:30 - 7:55]\n"
        "- Khi chấm trên 9 người thi thật (2.947 đoạn đo): nếu chỉ đoán bừa theo hoạt động nhiều nhất (Nằm), chỉ đúng 18,22%. CNN-B đạt trung bình 91,53%.\n"
        "- Điều thú vị là: bình thường ai cũng nghĩ mạng càng to, càng nhiều lớp sẽ càng giỏi. Nhưng thực tế CNN-C nặng gấp 2,4 lần và chạy lâu gấp đôi lại chỉ được 91,26%.\n"
        "- Nhóm kiểm tra kỹ bằng thống kê (p từ 0,27 trở lên): sự chênh lệch giữa 3 bản quá nhỏ, không đủ để nói bản phức tạp hơn thực sự tốt hơn."
    )
    add_kpi_pillar(s7_res, 0.55, 1.35, 2.85, 1.55, "91,53%", "Tỷ lệ đoán đúng (CNN-B)", "Trung bình 3 lượt (± 0,45%)", filled=True, accent=TEAL_MAIN)
    add_kpi_pillar(s7_res, 3.60, 1.35, 2.85, 1.55, "0,9161", "Điểm cân bằng 6 việc", "Macro-F1 (± 0,0046)", filled=True, accent=TEAL_DARK)
    add_kpi_pillar(s7_res, 6.65, 1.35, 2.85, 1.55, "18,22%", "Mốc đoán bừa 1 việc", "Luôn đoán 'Nằm' (rất yếu)", filled=False, accent=TEXT_MUTED)
    add_kpi_pillar(s7_res, 9.70, 1.35, 3.08, 1.55, "Không hơn", "Bản nặng vs Bản vừa", "Chênh lệch không rõ rệt (p ≥ 0,27)", filled=False, accent=TEAL_MAIN)

    add_picture_card(s7_res, FIG_SWD / "swd_02_model_comparison.png", 0.55, 3.12, 7.75, 3.80)
    add_clean_card(
        s7_res, 8.52, 3.12, 4.26, 3.80,
        "Nhìn nhanh 3 phiên bản",
        "• CNN-A (nhẹ): 90,69%  |  học 29 giây\n"
        "• CNN-B (vừa): 91,53%  |  học 35 giây\n"
        "• CNN-C (nặng): 91,26%  |  học 72 giây\n\n"
        "• Bài học đầu tiên: Với dữ liệu cỡ nhỏ, thêm lớp chỉ làm máy nặng hơn chứ không tự động giỏi hơn.\n\n"
        "→ Nhưng khoan: 91,5% nghe có vẻ ổn, liệu bên dưới có vấn đề gì không?",
        accent=TEAL_MAIN, body_size=12.2
    )

    # =========================================================================
    # SLIDE 8: LEARNING CURVES & GAP
    # =========================================================================
    s8_lc = prs.slides.add_slide(blank)
    add_chrome(
        s8_lc, 8, TOTAL,
        "4. Chuyện gì xảy ra trong lúc máy học?",
        "Phải cho máy dừng học sớm kẻo 'học vẹt' — và điểm thi thật tụt mất 3,5%",
        "[7:55 - 9:00]\n"
        "- Nhìn vào đường học của CNN-B: đường xanh (lúc ôn bài) càng học lỗi càng giảm, nhưng đường cam (lúc kiểm tra trên 4 người khác) chỉ giảm lúc đầu rồi lại tăng lên.\n"
        "- Nghĩa là học lâu quá máy bắt đầu 'học vẹt' thói quen của 17 người cũ. Nhờ tự động lưu lại đúng thời điểm tốt nhất (vòng 2, 12 và 8) nên máy tránh được chuyện này.\n"
        "- Tuy vậy, từ 4 người chọn (95,04%) sang 9 người thi thật (91,53%) vẫn hụt đi 3,51%. Vậy 3,5% đó rơi đi đâu?"
    )
    add_picture_card(s8_lc, FIG_SWD / "swd_08_learning_curves.png", 0.55, 1.35, 7.55, 5.55)
    add_clean_card(
        s8_lc, 8.35, 1.35, 4.43, 2.58,
        "Dừng đúng lúc tránh 'học vẹt'",
        "• Đường xám (ôn bài) giảm mãi, nhưng đường xanh (kiểm tra) sớm bật lên.\n"
        "• Tự lưu điểm tốt nhất tại vòng 2, 12 và 8.",
        accent=TEAL_DARK, body_size=12.5
    )
    add_clean_card(
        s8_lc, 8.35, 4.15, 4.43, 2.75,
        "Hụt 3,51% khi sang người mới",
        "• 4 người chọn máy: 95,04%\n"
        "• 9 người thi thật: 91,53%\n\n"
        "→ 3,5% rơi đi đó nằm ở đâu? Mở chi tiết từng việc & từng người!",
        accent=CORAL, fill_color=CORAL_SOFT, body_size=12.5
    )

    # =========================================================================
    # SLIDE 9: BLIND SPOT #1 — SITTING VS STANDING
    # =========================================================================
    s9_cm = prs.slides.add_slide(blank)
    add_chrome(
        s9_cm, 9, TOTAL,
        "5. Điểm yếu #1 — Máy hay đoán nhầm việc gì?",
        "Cứ 4 lần máy đoán sai thì có tới 3 lần là nhầm giữa Ngồi và Đứng",
        "[9:00 - 10:15]\n"
        "- Mở bảng đối chiếu từng hoạt động ra là thấy ngay vấn đề.\n"
        "- Với những việc có chuyển động rõ như Đi bộ, Leo cầu thang hay Nằm hẳn xuống, máy làm cực tốt — đúng từ 94% đến gần 100%.\n"
        "- Nhưng nhìn sang Ngồi và Đứng: có tới 104 lần đang Ngồi bị máy đoán là Đứng, và 93 lần đang Đứng bị đoán là Ngồi. Riêng 1 cặp này đã chiếm 74,3% đến 78,4% tổng số lỗi!"
    )
    add_picture_card(s9_cm, FIG_SWD / "swd_03_confusion_cnn_b.png", 0.55, 1.35, 8.20, 5.55)
    add_kpi_pillar(s9_cm, 8.95, 1.35, 3.83, 1.48, "74% – 78%", "Tỷ lệ lỗi rơi vào Ngồi ↔ Đứng", "197 / 190 / 189 lần nhầm qua 3 lượt", filled=True, accent=CORAL)
    add_clean_card(
        s9_cm, 8.95, 3.03, 3.83, 3.87,
        "Tỷ lệ nhận đúng từng hoạt động",
        "• Nằm: 99,9% (gần như tuyệt đối)\n"
        "• Đi bộ: 98,5%\n"
        "• Xuống cầu thang: 98,3%\n"
        "• Lên cầu thang: 93,8%\n\n"
        "• Đứng: chỉ còn 82,9%\n"
        "• Ngồi: tụt xuống 76,7%\n\n"
        "→ Điểm chung >91% che giấu điểm yếu lớn khi người dùng đứng yên hay ngồi yên!",
        accent=CORAL, fill_color=CORAL_SOFT, body_size=12.0
    )

    # =========================================================================
    # SLIDE 10: BLIND SPOT #2 — SUBJECT ID 10 VS ID 24
    # =========================================================================
    s10_sub = prs.slides.add_slide(blank)
    add_chrome(
        s10_sub, 10, TOTAL,
        "5. Điểm yếu #2 — Có phải ai đeo máy cũng đúng như nhau?",
        "Điểm trung bình 91,5% che giấu việc người ID 10 chỉ đoán đúng 71,9%",
        "[10:15 - 11:20]\n"
        "- Khi tách riêng từng người trong 9 người thi thật, sự chênh lệch khá giật mình: người ID 24 đúng gần như tuyệt đối 99,91%, nhưng người ID 10 lại tụt xuống còn 71,88%.\n"
        "- Điều này nhắc một chuyện rất thực tế: điểm trung bình cao không bảo đảm ai dùng cũng tốt như nhau.\n"
        "- Lúc này trong đầu nhóm hiện lên 2 câu hỏi lớn: (1) Vì sao máy cứ lẫn lộn Ngồi với Đứng? (2) Người ID 10 bị thấp là do dữ liệu của họ ghi sai nhãn, hay do mạng AI chưa hiểu nổi dáng người này?"
    )
    add_picture_card(s10_sub, FIG_SWD / "swd_04_subject_accuracy.png", 0.55, 1.35, 7.80, 5.55)
    add_kpi_pillar(s10_sub, 8.55, 1.35, 2.00, 1.48, "71,88%", "Thấp nhất", "Người số 10", filled=True, accent=CORAL)
    add_kpi_pillar(s10_sub, 10.75, 1.35, 2.03, 1.48, "99,91%", "Cao nhất", "Người số 24", filled=True, accent=TEAL_MAIN)
    add_clean_card(
        s10_sub, 8.55, 3.03, 4.23, 3.87,
        "2 câu hỏi cần làm rõ tận gốc",
        "• Trung bình 91,5% không bảo đảm ai dùng cũng như nhau.\n\n"
        "1. Trong mắt máy, Ngồi & Đứng giống nhau cỡ nào?\n\n"
        "2. Người số 10 thấp là do sai nhãn hay do dáng người riêng?",
        accent=TEAL_DARK, fill_color=TEAL_SOFT, body_size=12.8
    )

    # =========================================================================
    # SLIDE 11: INSIDE THE BLACK BOX — t-SNE
    # =========================================================================
    s11_tsne = prs.slides.add_slide(blank)
    add_chrome(
        s11_tsne, 11, TOTAL,
        "6. Mở 'hộp đen' xem máy đang nhìn thấy gì",
        "Bản đồ góc nhìn của máy: 4 việc tách rất sạch, riêng Ngồi–Đứng & ID 10 dính vào nhau",
        "[11:20 - 12:45]\n"
        "- Thay vì đoán mò, nhóm rút phần 'suy nghĩ bên trong' của CNN-B ra rồi vẽ thành bản đồ 2 chiều: những đoạn tín hiệu nào máy thấy giống nhau sẽ nằm gần nhau.\n"
        "- Nhìn bên trái: Đi bộ, Lên cầu thang, Xuống cầu thang và Nằm đứng tách thành 4 cụm cực kỳ rõ ràng. Riêng Ngồi (hồng) và Đứng (vàng) ở góc dưới trái lại trộn lẫn vào nhau.\n"
        "- Nhìn bên phải: Các chấm xanh của người số 24 nằm gọn giữa tâm mọi cụm; còn chấm đỏ của người số 10 bị trôi ra rìa và rơi thẳng vào chỗ giao nhau giữa Ngồi và Đứng."
    )
    add_picture_card(s11_tsne, FIG_V2 / "fig3_cnn_b_tsne_embeddings.png", 0.55, 1.30, 12.23, 4.55)
    add_clean_card(
        s11_tsne, 0.55, 5.98, 5.95, 1.00,
        "Hình (A) — Trong mắt máy, Ngồi và Đứng bị trộn lẫn",
        "4 hoạt động còn lại tách thành 4 cụm rất sạch; riêng Ngồi (hồng) và Đứng (vàng) dính vào nhau ngay từ cách máy nhìn tín hiệu.",
        accent=TEAL_DARK, title_size=11.5, body_size=11.0
    )
    add_clean_card(
        s11_tsne, 6.80, 5.98, 5.98, 1.00,
        "Hình (B) — Vì sao người số 10 bị tụt điểm?",
        "Người số 24 (xanh) nằm đúng tâm chuẩn; người số 10 (đỏ) bị lệch ra rìa và rơi đúng vào vùng lẫn lộn Ngồi–Đứng.",
        accent=CORAL, fill_color=CORAL_SOFT, title_size=11.5, body_size=11.0
    )

    # =========================================================================
    # SLIDE 12: CONFIDENCE & OVERCONFIDENT ERRORS
    # =========================================================================
    s12_ece = prs.slides.add_slide(blank)
    add_chrome(
        s12_ece, 12, TOTAL,
        "6. Khi đoán nhầm, máy có biết mình đang phân vân không?",
        "Cảnh báo 'tự tin sai': Cứ 3 lần nhầm Ngồi–Đứng thì có hơn 1 lần máy vẫn chắc chắn ≥ 80%",
        "[12:45 - 13:50]\n"
        "- Nhóm tự hỏi một chuyện rất thực tế: nếu máy hay nhầm Ngồi với Đứng, liệu lúc nhầm nó có 'phân vân' kiểu 50–50 để mình cảnh báo người dùng không?\n"
        "- Tiếc là không đơn giản vậy. Khi đoán đúng, máy tự tin khoảng 94%–97%. Nhưng ngay cả lúc ĐOÁN NHẦM giữa Ngồi và Đứng, độ tự tin trung bình của máy vẫn lên tới 72%–78%.\n"
        "- Thậm chí có từ 29% đến gần 47% số lần nhầm máy vẫn khẳng định chắc nịch từ 80% trở lên → không thể chỉ lọc bằng mức độ tự tin."
    )
    add_picture_card(s12_ece, FIG_SWD / "swd_05_confidence_calibration.png", 0.55, 1.32, 8.20, 4.35)
    add_kpi_pillar(s12_ece, 8.95, 1.32, 3.83, 1.32, "0,0318", "Độ lệch tự tin chung", "Mức chung khá sát (ECE 3 lượt)", filled=True, accent=TEAL_MAIN)
    add_kpi_pillar(s12_ece, 8.95, 2.82, 3.83, 1.32, "72% – 78%", "Độ tự tin lúc NHẦM", "Trên riêng cặp Ngồi ↔ Đứng", filled=False, accent=CORAL)
    add_kpi_pillar(s12_ece, 8.95, 4.32, 3.83, 1.35, "29% – 47%", "Nhầm nhưng tự tin ≥ 80%", "Máy 'tự tin sai'", filled=True, accent=CORAL)

    add_pill(s12_ece, 0.55, 5.95, 12.23, 0.85,
             "Ý nghĩa thực tế: Vì máy thường đoán nhầm Ngồi–Đứng với vẻ rất chắc chắn, ta không thể chỉ đặt luật 'dưới 80% thì hỏi lại'\n"
             "mà cần cải thiện chính cách biểu diễn tín hiệu hoặc bổ sung thông tin về góc nghiêng cơ thể.",
             bg=TEAL_SOFT, fg=TEAL_DARK, size=11.5, bold=True, border=BORDER_MINT)

    # =========================================================================
    # SLIDE 13: PLOT TWIST — CNN vs 561 HANDCRAFTED FEATURES
    # =========================================================================
    s13_e3 = prs.slides.add_slide(blank)
    add_chrome(
        s13_e3, 13, TOTAL,
        "7. Bước ngoặt: Đọ sức với cách làm truyền thống",
        "Đặt cạnh 561 chỉ số do chuyên gia tính sẵn: CNN-B ngang Random Forest, thua SVM",
        "[13:50 - 15:25]\n"
        "- Thắng cách đoán bừa 18% thì dễ rồi, nhưng đặt mạng AI CNN-B cạnh các thuật toán truyền thống dùng 561 chỉ số do chuyên gia tính sẵn thì sao? Nhóm chạy công bằng trên đúng cùng 17/4/9 người.\n"
        "- Kết quả khá bất ngờ: CNN-B (91,53%) gần như ngang ngửa Random Forest (92,03%). Nhưng thuật toán SVM chỉ học mất hơn 2 giây lại đoán đúng tới 95,35%, cắt lỗi Ngồi–Đứng từ 192 xuống còn 78!\n"
        "- Tuy nhiên xét trên từng cá nhân trong 9 người, không phải ai SVM cũng thắng (trên 3 người ID 12, 20, 24 thì CNN-B vẫn ngang hoặc nhỉnh hơn)."
    )
    add_picture_card(s13_e3, FIG_SWD / "swd_06_cnn_vs_handcrafted.png", 0.55, 1.30, 12.23, 3.15)
    add_table(
        s13_e3, 0.55, 4.60, 12.23, 2.28,
        headers=["Cách làm", "Dữ liệu đầu vào", "Tỷ lệ đoán đúng", "Điểm cân bằng", "Lỗi Ngồi↔Đứng", "So với CNN-B (kiểm tra thống kê)"],
        rows=[
            ["CNN-B (AI 2 tầng)", "9 dòng tín hiệu thô", "91,53% ± 0,45", "0,9161", "192 lần", "Mốc đang so sánh"],
            ["Random Forest", "561 chỉ số tính sẵn", "92,03% ± 0,18", "0,9187", "110 lần", "Ngang ngửa (chênh không đáng kể)"],
            ["SVM (truyền thống)", "561 chỉ số tính sẵn", "95,35%", "0,9528", "78 lần", "Cao hơn rõ mức đoạn đo (mức người p=0,25)"],
        ],
        font_size=11.2,
        col_widths=[2.25, 1.85, 1.80, 1.45, 1.45, 3.43]
    )

    # =========================================================================
    # SLIDE 14: WHO WINS WHERE? DYNAMIC VS STATIC & SENSOR STUDY
    # =========================================================================
    s14_dyn = prs.slides.add_slide(blank)
    add_chrome(
        s14_dyn, 14, TOTAL,
        "7. Ai mạnh ở đâu? & Thử bỏ bớt cảm biến",
        "AI 1D CNN thắng động tác di chuyển — 561 chỉ số thắng tư thế tĩnh & cứu ID 10",
        "[15:25 - 16:55]\n"
        "- Nhìn biểu đồ từng hoạt động là mọi mảnh ghép khớp lại ngay:\n"
        "  • Với hoạt động có nhịp chuyển động rõ như Xuống cầu thang, CNN-B tự nhìn sóng thô đoán đúng tới 98,3% — vượt cả SVM (91,9%) lẫn Random Forest (87,7%) mà chẳng cần chuyên gia ngồi tính 561 chỉ số.\n"
        "  • Với Ngồi và Đứng trên tập dữ liệu nhỏ (chỉ 17 người học), 561 chỉ số có sẵn góc nghiêng trọng lực giúp SVM giảm gần 60% lỗi và kéo chính người số 10 từ 71,9% vọt lên 90,1% — chứng minh dữ liệu của người số 10 hoàn toàn không bị ghi sai!\n"
        "  • Ngoài ra, khi thử bỏ bớt cảm biến, dùng đủ cả 9 dòng tín hiệu vẫn cho kết quả cân bằng tốt nhất."
    )
    add_picture_card(s14_dyn, FIG_SWD / "swd_07_dynamic_vs_static_dumbbell.png", 0.55, 1.35, 7.65, 4.35)
    add_clean_card(
        s14_dyn, 8.40, 1.35, 4.38, 2.75,
        "Mỗi bên mạnh một mảng rất rõ",
        "• Xuống cầu thang: CNN-B 98,3% > SVM 91,9% > RF 87,7%.\n"
        "• Ngồi / Đứng: SVM đạt 90,4% / 93,8% (giảm gần 60% lỗi).\n"
        "• Người số 10: SVM kéo từ 71,9% → 90,1% (+18,3%)\n"
        "  → Chứng minh dữ liệu người số 10 không bị sai nhãn!",
        accent=CORAL, fill_color=CORAL_SOFT, body_size=11.8
    )
    add_clean_card(
        s14_dyn, 8.40, 4.28, 4.38, 2.58,
        "Thử bỏ bớt cảm biến (trên 4 người chọn)",
        "• Dùng đủ 9 dòng tín hiệu: tốt nhất (điểm cân bằng 0,9535).\n"
        "• Chỉ dùng gia tốc kế: vẫn khá tốt (0,9162); chỉ dùng con quay: yếu (0,7696).\n"
        "• Cảnh giác: Bỏ gia tốc tổng giảm nhầm Ngồi–Đứng nhưng lại làm tăng nhầm Ngồi sang Nằm.",
        accent=TEAL_MAIN, fill_color=TEAL_SOFT, body_size=11.8
    )
    add_textbox(s14_dyn, 0.55, 5.82, 7.65, 1.05,
                "Tóm lại: Khi dữ liệu còn nhỏ (17 người học), 561 chỉ số tính sẵn góc nghiêng giúp SVM tách Ngồi–Đứng giỏi hơn; "
                "còn mạng 1D CNN tự học từ sóng thô lại xuất sắc hơn hẳn ở các động tác di chuyển theo nhịp.",
                size=11.5, italic=True, color=TEAL_DARK)

    # =========================================================================
    # SLIDE 15: HONEST LIMITATIONS & 4 TAKEAWAYS
    # =========================================================================
    s15_lim = prs.slides.add_slide(blank)
    add_chrome(
        s15_lim, 15, TOTAL,
        "8. Tự soi lại giới hạn & Chốt 4 câu trả lời",
        "Nhìn thẳng vào 4 giới hạn của bài làm và kết luận công bằng cho 4 giả thuyết",
        "[16:55 - 19:00]\n"
        "- Trước khi kết thúc, nhóm tự soi lại 4 giới hạn một cách thẳng thắn: cách chia dữ liệu đã rất sạch, nhưng tập thi chỉ có 9 người, các đoạn đo vẫn chồng lên nhau 50%, và mọi thí nghiệm mới nằm ở việc đeo điện thoại cố định bên eo — chưa thử bỏ túi quần hay đồng hồ thông minh.\n"
        "- Chốt lại 4 câu trả lời ngắn gọn trong bảng: AI 1D CNN làm rất tốt trên chuyển động, không cần làm mạng quá sâu cho dữ liệu nhỏ, và tương lai tốt nhất là kết hợp ưu điểm của cả hai hướng."
    )
    threats = [
        ("1. Cách làm có sạch không?", "Đã tách cứng người 17/4/9, chuẩn hóa trên nhóm học và niêm phong mã khóa trước khi chấm thi.", TEAL_MAIN),
        ("2. So sánh có vướng gì?", "Tăng lớp CNN đổi cả độ rộng góc nhìn; các đoạn đo chồng lấn 50% nên không độc lập hoàn toàn.", TEAL_DARK),
        ("3. Số người đủ lớn chưa?", "Nhóm thi chỉ có 9 người nên chưa đủ mạnh để khẳng định tuyệt đối cho toàn bộ dân số.", AMBER),
        ("4. Ra đời thật dùng được ngay?", "Chưa: dữ liệu mới chỉ đeo điện thoại cố định ở eo; chưa thử túi quần, đồng hồ hay đo pin.", CORAL),
    ]
    for i, (t_title, t_body, t_col) in enumerate(threats):
        add_clean_card(s15_lim, 0.55 + i * 3.10, 1.30, 2.93, 1.95, t_title, t_body, accent=t_col, title_size=11.8, body_size=10.8)

    add_table(
        s15_lim, 0.55, 3.45, 12.23, 2.55,
        headers=["Câu hỏi / Giả thuyết", "Kết quả đo được thực tế", "Kết luận rút ra"],
        rows=[
            ["H1. AI CNN có thắng đoán bừa?", "91,53% so với đoán bừa 18,22%", "Đúng rõ ràng trên cả 9 người mới"],
            ["H2. Ngồi–Đứng có dễ nhầm nhất?", "Chiếm 74–78% tổng lỗi; trộn lẫn trên bản đồ", "Đúng: đây là điểm yếu lớn nhất của CNN gọn"],
            ["H3. Mạng nặng hơn có giỏi hơn?", "CNN-B 91,53% > C 91,26% > A 90,69%", "Chưa chắc: nặng gấp đôi nhưng không giỏi hơn"],
            ["H4. So với cách làm truyền thống?", "Ngang Random Forest (92,0%); thua SVM (95,4%)", "CNN thắng động tác di chuyển; SVM thắng tư thế tĩnh"],
        ],
        font_size=11.2,
        col_widths=[3.10, 4.15, 4.98]
    )
    add_pill(s15_lim, 0.55, 6.22, 12.23, 0.52,
             "Hướng đi tiếp: Thử chia luân phiên trên cả 30 người  •  Kết hợp AI 1D CNN với góc nghiêng / tần số  •  Thử trên điện thoại ngoài đời thật.",
             bg=TEAL_SOFT, fg=TEAL_DARK, size=11.0, bold=True, border=BORDER_MINT)

    # =========================================================================
    # SLIDE 16: THANK YOU
    # =========================================================================
    s16 = prs.slides.add_slide(blank)
    set_bg(s16, WHITE)
    add_decor_blobs(s16, cover_mode=True)

    top_e = s16.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.10))
    top_e.fill.solid()
    top_e.fill.fore_color.rgb = TEAL_MAIN
    top_e.line.fill.background()

    add_textbox(s16, 1.0, 1.35, 11.33, 0.40,
                "TRƯỜNG ĐẠI HỌC SÀI GÒN  •  KHOA TOÁN - ỨNG DỤNG",
                size=13, bold=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    add_textbox(s16, 1.0, 2.35, 11.33, 1.00, "XIN CẢM ƠN", size=44, bold=True, color=TEAL_MAIN, align=PP_ALIGN.CENTER)
    add_textbox(s16, 1.0, 3.30, 11.33, 0.80, "ĐÃ LẮNG NGHE", size=34, bold=True, color=TEAL_DARK, align=PP_ALIGN.CENTER)

    add_textbox(s16, 1.8, 4.45, 9.73, 0.85,
                "Kính mời Quý Thầy Cô và các bạn đặt câu hỏi.\n"
                "Toàn bộ mã nguồn và dấu kiểm chứng kết quả đều sẵn sàng để đối chiếu lại.",
                size=14.5, italic=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    add_pill(s16, 4.15, 5.65, 5.03, 0.48,
             "Sẵn sàng trao đổi & Q&A  |  2026",
             bg=TEAL_LIGHT, fg=TEAL_DARK, size=12, bold=True, border=TEAL_MAIN)

    s16.notes_slide.notes_text_frame.text = (
        "[19:00 - 20:00] Kết thúc & Chuẩn bị Q&A:\n"
        "- Điều nhóm tâm đắc nhất không phải là con số 91,5% hay 95,4%, mà là giữ dữ liệu sạch, dám nói thật chỗ mô hình mình chọn còn yếu, và mọi con số đều kiểm chứng lại được.\n"
        "- Cảm ơn quý Thầy Cô và các bạn đã lắng nghe!\n\n"
        "Gợi ý trả lời nhanh 4 câu hay bị hỏi:\n"
        "1. Sao SVM (95,4%) cao hơn CNN (91,5%)? → Dữ liệu nhỏ (17 người học), 561 chỉ số có sẵn góc trọng lực tách Ngồi–Đứng tốt; nhưng CNN không cần tính chỉ số vẫn thắng SVM ở động tác Xuống cầu thang (98,3% vs 91,9%).\n"
        "2. Sao kiểm tra theo đoạn đo thì chênh rõ (p=2,6e-14) mà theo 9 người lại chưa rõ (p=0,25)? → Vì đoạn đo chồng lên nhau 50%, và trên 3/9 người (ID 12, 20, 24) CNN-B vẫn ngang hoặc nhỉnh hơn SVM.\n"
        "3. Chạy thêm SVM sau có bị ăn gian đề thi không? → Không, kết quả cũ được niêm phong nguyên vẹn; SVM chọn cấu hình chỉ trên 4 người chọn trước khi chấm thi.\n"
        "4. Sao biết người ID 10 không bị ghi sai nhãn? → Đưa đúng dữ liệu người ID 10 sang SVM thì độ chính xác vọt từ 71,9% lên 90,1%."
    )

    OUT_PPTX.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT_PPTX))
    print(f"Saved 16-slide everyday-Vietnamese presentation to {OUT_PPTX}")


if __name__ == "__main__":
    main()
