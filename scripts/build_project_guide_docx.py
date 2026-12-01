"""Generate a comprehensive, easy-to-read Word guide explaining the entire HAR 1D CNN project for everyone.

Output: report/Huong_dan_Doc_hieu_Toan_bo_Du_an_HAR_CNN.docx
"""
from pathlib import Path
import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
OUT_DOCX = ROOT / "report" / "Huong_dan_Doc_hieu_Toan_bo_Du_an_HAR_CNN.docx"
FIG_RPT = ROOT / "report" / "figures"
FIG_SWD = ROOT / "report" / "figures_swd"
FIG_V2 = ROOT / "results_academic_v2" / "figures"

FONT_NAME = "Times New Roman"
BLACK = RGBColor(0, 0, 0)
TEAL_DARK = RGBColor(0x0A, 0x5C, 0x63)
MUTED = RGBColor(0x47, 0x55, 0x69)


def set_run(run, size=12.5, bold=False, italic=False, color=BLACK, font_name=FONT_NAME):
    run.font.name = font_name
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = color
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), font_name)


def add_p(doc, text="", size=12.5, bold=False, italic=False, color=BLACK,
          align=WD_ALIGN_PARAGRAPH.LEFT, sb=0, sa=6, ls=1.4, first_line=0.0, left_indent=0.0,
          page_break=False, keep_next=False):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(sb)
    pf.space_after = Pt(sa)
    pf.line_spacing = ls
    if first_line:
        pf.first_line_indent = Cm(first_line)
    if left_indent:
        pf.left_indent = Cm(left_indent)
    pf.page_break_before = page_break
    pf.keep_with_next = keep_next
    if text:
        r = p.add_run(text)
        set_run(r, size=size, bold=bold, italic=italic, color=color)
    return p


def add_h1(doc, text, page_break=False):
    return add_p(doc, text, size=15, bold=True, color=TEAL_DARK, sb=14, sa=8, ls=1.25, page_break=page_break, keep_next=True)


def add_h2(doc, text):
    return add_p(doc, text, size=13, bold=True, color=BLACK, sb=10, sa=5, ls=1.25, keep_next=True)


def add_bullet(doc, lead, body):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.space_before = Pt(1)
    pf.space_after = Pt(4)
    pf.line_spacing = 1.35
    pf.left_indent = Cm(0.75)
    pf.first_line_indent = Cm(-0.35)
    r1 = p.add_run("• " + lead)
    set_run(r1, size=12.5, bold=True)
    r2 = p.add_run(body)
    set_run(r2, size=12.5, bold=False)
    return p


def add_code(doc, text):
    p = add_p(doc, "", sb=3, sa=6, ls=1.15, left_indent=0.8)
    r = p.add_run(text)
    set_run(r, size=10.5, font_name="Consolas", color=RGBColor(0x1E, 0x29, 0x3B))
    return p


def add_figure(doc, path, caption, width_in=5.8):
    p_img = add_p(doc, "", align=WD_ALIGN_PARAGRAPH.CENTER, sb=6, sa=3, ls=1.0, keep_next=True)
    p_img.add_run().add_picture(str(path), width=Inches(width_in))
    add_p(doc, caption, size=11, italic=True, color=MUTED, align=WD_ALIGN_PARAGRAPH.CENTER, sb=1, sa=10, ls=1.2)


def add_bw_table(doc, headers, rows, col_widths_cm=None):
    ncols = len(headers)
    tbl = doc.add_table(rows=1 + len(rows), cols=ncols)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False

    total_cm = 15.8
    if col_widths_cm is None:
        col_widths_cm = [round(total_cm / ncols, 2)] * ncols
    col_dxas = [int(round(w * 567)) for w in col_widths_cm]
    total_dxa = sum(col_dxas)

    tblPr = tbl._tbl.tblPr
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
    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), str(total_dxa))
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

    for ri, rdata in enumerate([headers] + rows):
        is_hdr = ri == 0
        row = tbl.rows[ri]
        trPr = row._tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:cantSplit"))
        if is_hdr:
            trPr.append(OxmlElement("w:tblHeader"))
        for ci, val in enumerate(rdata):
            cell = row.cells[ci]
            tcPr = cell._tc.get_or_add_tcPr()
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
            vA = OxmlElement("w:vAlign")
            vA.set(qn("w:val"), "center")
            tcPr.append(vA)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if is_hdr else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.15
            p.text = ""
            r = p.add_run(str(val))
            set_run(r, size=11.0, bold=is_hdr)

    add_p(doc, "", sb=0, sa=4, ls=1.0)


def main():
    doc = docx.Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.left_margin = Cm(2.8)
    sec.right_margin = Cm(2.4)
    sec.top_margin = Cm(2.2)
    sec.bottom_margin = Cm(2.2)

    # Centered page numbers in footer
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fr = fp.add_run()
    set_run(fr, size=11, color=MUTED)
    for xml_s in (
        f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>',
        f'<w:instrText {nsdecls("w")} xml:space="preserve"> PAGE </w:instrText>',
        f'<w:fldChar {nsdecls("w")} w:fldCharType="separate"/>',
        f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>',
    ):
        fr._r.append(parse_xml(xml_s))

    # =========================================================================
    # TITLE HEADER
    # =========================================================================
    add_p(doc, "TRƯỜNG ĐẠI HỌC SÀI GÒN  •  KHOA TOÁN - ỨNG DỤNG", size=11, bold=True, color=MUTED, align=WD_ALIGN_PARAGRAPH.CENTER, sa=4)
    add_p(doc, "CẨM NANG ĐỌC HIỂU TOÀN BỘ DỰ ÁN", size=20, bold=True, color=TEAL_DARK, align=WD_ALIGN_PARAGRAPH.CENTER, sb=6, sa=4)
    add_p(doc, "Nhận dạng hoạt động con người từ cảm biến điện thoại thông minh bằng mạng 1D CNN", size=13.5, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, sa=6)
    add_p(doc, "Tài liệu giải thích toàn diện bằng ngôn ngữ dễ hiểu — dành cho thành viên nhóm, người đọc không chuyên và bất kỳ ai muốn nắm rõ cách dự án hoạt động từ A đến Z.",
          size=11.5, italic=True, color=MUTED, align=WD_ALIGN_PARAGRAPH.CENTER, sa=14)

    # =========================================================================
    # PHẦN 1
    # =========================================================================
    add_h1(doc, "1. Dự án này làm gì? (Giải thích nhanh trong 2 phút)")
    add_p(doc,
          "Mỗi chiếc điện thoại thông minh bạn mang theo hằng ngày đều có sẵn các cảm biến đo chuyển động tí hon bên trong. "
          "Dự án này trả lời một câu hỏi rất gần gũi: chỉ cần đọc tín hiệu rung lắc và độ nghiêng từ chiếc điện thoại đeo bên eo, "
          "liệu một mô hình trí tuệ nhân tạo gọn nhẹ (1D CNN) có thể đoán đúng người dùng đang làm 1 trong 6 việc — Đi bộ, Lên cầu thang, "
          "Xuống cầu thang, Ngồi, Đứng, hay Nằm — kể cả trên những người hoàn toàn mới chưa từng xuất hiện lúc dạy máy hay không?")
    add_p(doc,
          "Dự án được xây dựng cho môn Phương pháp nghiên cứu khoa học trong Khoa học dữ liệu, dựa trên bài báo nền tảng của "
          "Ronao và Cho (2016) và bộ dữ liệu công khai UCI HAR (30 người tham gia). Điểm khác biệt đáng tự hào của dự án là không chỉ "
          "chạy ra một con số Accuracy cho đẹp, mà đặt kỷ luật thí nghiệm lên hàng đầu: chống rò rỉ dữ liệu, niêm phong kết quả bằng mã khóa SHA-256, "
          "mổ xẻ tận gốc điểm yếu của mô hình và so sánh sòng phẳng với các thuật toán truyền thống.")

    add_h2(doc, "1.1. Thiết bị cảm biến hoạt động ra sao?")
    add_p(doc,
          "Trong thí nghiệm UCI HAR, 30 người tham gia đeo một chiếc smartphone cố định tại eo. Chip cảm biến (MEMS IMU) bên trong "
          "điện thoại ghi lại số đo 50 lần mỗi giây (tần số 50 Hz). Dữ liệu được cắt thành từng đoạn dài 2,56 giây (tương đương 128 thời điểm), "
          "mỗi đoạn nối tiếp nhau và chồng lấn 50%.")
    add_bullet(doc, "Gia tốc kế 3 trục (X, Y, Z — mũi tên xanh): ",
               "Đo lực rung lắc khi cơ thể di chuyển lẫn hướng lực hút trái đất (trọng lực). Bộ dữ liệu tách thành 6 dòng tín hiệu: "
               "3 dòng gia tốc tổng (total_acc, gồm cả trọng lực) và 3 dòng gia tốc cơ thể (body_acc, đã lọc bỏ trọng lực).")
    add_bullet(doc, "Con quay hồi chuyển 3 trục (X, Y, Z — mũi tên cam): ",
               "Đo tốc độ xoay, nghiêng của cơ thể quanh 3 trục (3 dòng body_gyro). Ghép tất cả lại ta có đúng 9 dòng tín hiệu đầu vào cho mạng AI.")

    add_figure(doc, FIG_RPT / "smartphone_imu_setup.png",
               "Hình 1. Vị trí đeo smartphone tại eo (50 Hz) cùng 3 trục Gia tốc kế và 3 trục Con quay hồi chuyển.")

    # =========================================================================
    # PHẦN 2
    # =========================================================================
    add_h1(doc, "2. Làm sao để máy không 'học tủ'? (Kỷ luật chống rò rỉ dữ liệu)")
    add_p(doc,
          "Nhiều bài chia sẻ trên mạng đạt tới 98%–99% trên bộ dữ liệu UCI HAR, nhưng phần lớn là điểm số ảo do rò rỉ dữ liệu. "
          "Lý do rất đơn giản: vì các đoạn đo dài 2,56 giây chồng lên nhau tới 50%, nếu trộn tất cả 10.299 đoạn lại rồi chia ngẫu nhiên 80/20, "
          "thì nửa sau của đoạn học chính là nửa đầu của đoạn thi — máy chỉ việc nhớ lại chứ không thực sự biết đoán trên người mới.")
    add_p(doc, "Để kết quả thật sự đáng tin, dự án áp dụng 3 lớp bảo vệ nghiêm ngặt:")
    add_bullet(doc, "Lớp 1 — Tách cứng theo từng người (0 người trùng nhau): ",
               "30 người được chia tuyệt đối thành 3 nhóm: 17 người dạy máy (Fit-train: 5.982 đoạn), 4 người chọn máy (Validation cố định ID 5, 11, 19, 26: 1.370 đoạn), "
               "và 9 người thi thật (Test chính thức: 2.947 đoạn).")
    add_bullet(doc, "Lớp 2 — Chuẩn hóa chỉ trên 17 người dạy máy: ",
               "Trung bình và độ lệch chuẩn (Z-score) để đưa 9 dòng tín hiệu về cùng thang đo chỉ được tính trên 5.982 đoạn dạy máy, rồi áp nguyên trạng sang nhóm chọn và nhóm thi.")
    add_bullet(doc, "Lớp 3 — Niêm phong trước khi thi thật (protocol_lock.json): ",
               "Toàn bộ 9 mô hình huấn luyện xong được chọn ra bản tốt nhất chỉ dựa trên 4 người chọn, sau đó khóa mã băm SHA-256 của dữ liệu, mã nguồn và trọng số. "
               "Tập thi thật 9 người chỉ được chấm đúng một đợt duy nhất. Bất kỳ ai cũng có thể chạy lệnh `python -m har_project verify` để kiểm chứng không có sự chỉnh sửa gian lận.")

    add_figure(doc, FIG_SWD / "swd_01_class_distribution.png",
               "Hình 2. Phân bố 6 hoạt động trên 3 nhóm người hoàn toàn tách biệt (17 dạy máy / 4 chọn máy / 9 thi thật).")

    # =========================================================================
    # PHẦN 3
    # =========================================================================
    add_h1(doc, "3. Mạng AI 1D CNN hoạt động như thế nào?")
    add_p(doc,
          "Hãy tưởng tượng 9 dòng tín hiệu như 9 đường sóng điện tâm đồ chạy song song trong 2,56 giây. Mạng tích chập một chiều (1D CNN) "
          "hoạt động giống như việc trượt các 'kính lúp' dọc theo đường sóng để tự động phát hiện những hoa văn đặc trưng — chẳng hạn nhịp dậm chân đều đặn khi đi bộ, "
          "hay biên độ dao động mạnh khi lên xuống cầu thang — mà không cần con người phải ngồi tự nghĩ công thức.")
    add_p(doc,
          "Nhóm xây dựng 3 phiên bản từ nhẹ đến nặng để kiểm tra xem làm mạng sâu hơn có tự động giỏi hơn không. "
          "Cả 3 dùng chung phần đuôi gọn nhẹ (GlobalAveragePooling1D để tóm gọn đặc trưng → Dense 64 → Dropout 0,3 để tránh học vẹt → Softmax 6 lớp), "
          "và mỗi phiên bản đều chạy lặp lại độc lập 3 lần với 3 lượt gieo số ngẫu nhiên (seed 42, 123, 2026):")

    add_bw_table(
        doc,
        headers=["Phiên bản", "Cấu trúc tầng tìm mẫu sóng", "Số tham số", "Thời gian học TB", "Tỷ lệ đoán đúng (Thi thật)"],
        rows=[
            ["Đoán bừa (Baseline)", "Luôn đoán hoạt động nhiều nhất (Nằm)", "0", "0 giây", "18,22% (Macro-F1: 0,0514)"],
            ["CNN-A (Nhẹ)", "1 tầng: Conv64/k5 → MaxPool2", "7.494", "29,4 giây", "90,69% ± 0,31 (F1: 0,9082)"],
            ["CNN-B (Vừa — Chọn)", "2 tầng: + Conv128/k3", "36.294", "35,1 giây", "91,53% ± 0,45 (F1: 0,9161)"],
            ["CNN-C (Nặng)", "3 tầng: + Conv128/k3 thứ hai", "85.574", "71,8 giây", "91,26% ± 0,08 (F1: 0,9127)"],
        ],
        col_widths_cm=[3.2, 4.6, 2.2, 2.4, 3.4],
    )

    add_p(doc,
          "Một chi tiết quan trọng trong quá trình huấn luyện là cơ chế dừng sớm (Early Stopping): khi cho máy học lâu, độ lỗi trên 17 người ôn bài cứ giảm mãi, "
          "nhưng độ lỗi trên 4 người kiểm tra lại sớm bật ngược lên (dấu hiệu máy bắt đầu 'học vẹt' thói quen của 17 người cũ). "
          "Hệ thống tự động lưu lại đúng thời điểm tốt nhất — ở vòng học thứ 2, 12 và 8 — rồi dừng sớm.")

    add_figure(doc, FIG_SWD / "swd_08_learning_curves.png",
               "Hình 3. Quá trình học của CNN-B qua 3 lượt: chấm cam đánh dấu thời điểm lưu máy tốt nhất trước vùng bắt đầu học vẹt.", width_in=5.5)

    # =========================================================================
    # PHẦN 4
    # =========================================================================
    add_h1(doc, "4. Kết quả thi thật & Hai điểm yếu bất ngờ", page_break=True)
    add_p(doc,
          "Trên 2.947 đoạn đo của 9 người thi thật, CNN-B (bản được chọn trước thi) đạt trung bình 91,53% và cao nhất trong 3 bản CNN. "
          "Bản nặng nhất CNN-C có số tham số gấp 2,4 lần và chạy chậm gấp đôi nhưng điểm lại thấp hơn nhẹ (91,26%) — kiểm định thống kê xác nhận "
          "chênh lệch giữa 3 độ sâu không có ý nghĩa (p ≥ 0,27). Nói cách khác, trên dữ liệu cỡ nhỏ, mạng càng sâu không đồng nghĩa càng giỏi.")
    add_p(doc,
          "Tuy nhiên, nếu chỉ dừng ở con số hơn 91% thì ta sẽ bỏ sót hai điểm yếu cực kỳ quan trọng ẩn bên dưới:")

    add_h2(doc, "4.1. Điểm yếu #1: Cứ 4 lỗi thì có tới 3 lỗi rơi vào cặp Ngồi ↔ Đứng")
    add_p(doc,
          "Khi mở bảng đối chiếu từng hoạt động, CNN-B nhận dạng xuất sắc 4 hoạt động còn lại: Nằm (99,9%), Đi bộ (98,5%), Xuống cầu thang (98,3%) "
          "và Lên cầu thang (93,8%). Nhưng riêng cặp Ngồi (76,7%) và Đứng (82,9%) chiếm tới 74,3%–78,4% tổng số lỗi qua cả 3 lượt chạy (197, 190 và 189 lần nhầm hai chiều).")

    add_figure(doc, FIG_SWD / "swd_03_confusion_cnn_b.png",
               "Hình 4. Bảng đối chiếu dự đoán của CNN-B (lượt 42): khung cam khoanh vùng điểm nóng nhầm lẫn Ngồi ↔ Đứng.")

    add_h2(doc, "4.2. Điểm yếu #2: Điểm trung bình 91,5% che giấu người số 10 (71,9%)")
    add_p(doc,
          "Tách kết quả theo từng cá nhân trong 9 người thi thật, ta thấy sự chênh lệch rất rộng: người số 24 gần như đúng tuyệt đối (99,9%), "
          "trong khi người số 10 chỉ đạt 71,9% và người số 9 đạt 80,3%. Điều này nhắc một thực tế quan trọng: một con số trung bình đẹp không bảo đảm "
          "ai đeo điện thoại lên cũng nhận được trải nghiệm như nhau.")

    add_figure(doc, FIG_SWD / "swd_04_subject_accuracy.png",
               "Hình 5. Tỷ lệ đoán đúng của CNN-B theo từng người thi thật (sắp xếp từ thấp đến cao).")

    # =========================================================================
    # PHẦN 5
    # =========================================================================
    add_h1(doc, "5. Mở 'hộp đen' & Đọ sức với 561 chỉ số truyền thống (Protocol 2.0)", page_break=True)
    add_p(doc,
          "Hai điểm yếu ở Phần 4 đặt ra câu hỏi điều tra rất cụ thể: lỗi Ngồi–Đứng và việc người số 10 tụt điểm là do dữ liệu bị lỗi, "
          "hay do giới hạn của mạng CNN gọn nhẹ? Và nếu đặt CNN-B cạnh các thuật toán truyền thống dùng 561 chỉ số do chuyên gia tính sẵn của UCI HAR thì sao? "
          "Nhóm giữ nguyên bất biến toàn bộ kết quả cũ (`results/`) và chạy gói đánh giá mở rộng Protocol 2.0 vào thư mục riêng (`results_academic_v2/`).")

    add_h2(doc, "5.1. Soi vào 'góc nhìn của máy' (t-SNE) và cảnh báo 'tự tin sai' (ECE)")
    add_bullet(doc, "Bản đồ góc nhìn của máy (t-SNE 128 chiều): ",
               "Rút tầng đặc trưng bên trong CNN-B ra vẽ lên mặt phẳng 2 chiều: 4 hoạt động (Đi bộ, Lên/Xuống cầu thang, Nằm) tách thành 4 cụm rất sạch, "
               "nhưng Ngồi và Đứng trộn lẫn trực tiếp vào nhau. Người số 24 nằm gọn giữa tâm mọi cụm, còn người số 10 bị trôi lệch ra rìa và rơi đúng vào vùng giao Ngồi–Đứng.")
    add_bullet(doc, "Cảnh báo 'tự tin sai' (ECE trung bình 0,0318): ",
               "Khi đoán đúng, máy tự tin 94%–97%. Đáng lo là ngay cả lúc đoán NHẦM giữa Ngồi và Đứng, máy vẫn giữ độ tự tin trung bình 72%–78%, "
               "với 29%–47% số lỗi có xác suất khẳng định từ 80% trở lên. Vì vậy không thể chỉ đặt ngưỡng lọc đơn giản để loại bỏ lỗi.")

    add_figure(doc, FIG_V2 / "fig3_cnn_b_tsne_embeddings.png",
               "Hình 6. Không gian đặc trưng 128 chiều của CNN-B chiếu bằng t-SNE: (A) Ngồi & Đứng chồng lấn; (B) Người ID 10 bị lệch phân bố.", width_in=5.9)

    add_h2(doc, "5.2. Bước ngoặt: 1D CNN vs 561 chỉ số truyền thống (Random Forest & SVM)")
    add_p(doc,
          "Chạy Random Forest và RBF-SVM trên đúng cùng 17/4/9 người (chọn cấu hình chỉ bằng 4 người chọn trước khi thi thật), kết quả cho thấy sự bổ trợ rất thú vị:")
    add_bullet(doc, "Tổng thể: ",
               "CNN-B (91,53%) ngang ngửa Random Forest (92,03%, kiểm định không khác biệt thống kê). Nhưng RBF-SVM chỉ mất 2,3 giây huấn luyện lại đạt tới 95,35%, cắt lỗi Ngồi–Đứng từ 192 xuống còn 78 (giảm gần 60%).")
    add_bullet(doc, "Ai thắng ở đâu? ",
               "CNN-B học thẳng từ sóng thô lại thắng rõ ở động tác có chuyển động như Xuống cầu thang (98,3% so với 91,9% của SVM). "
               "Ngược lại, trên tập nhỏ chỉ có 17 người học, 561 chỉ số tính sẵn góc trọng lực giúp SVM tách tư thế tĩnh Ngồi–Đứng tốt hơn hẳn.")
    add_bullet(doc, "Giải oan cho người số 10: ",
               "Khi chuyển sang RBF-SVM, chính người số 10 nhảy vọt từ 71,9% lên 90,1% (+18,3%). Điều này chứng minh nhãn của người số 10 hoàn toàn nhất quán — vấn đề nằm ở giới hạn biểu diễn của CNN gọn trên tập dữ liệu nhỏ.")
    add_bullet(doc, "Khảo sát 5 nhóm cảm biến (Validation): ",
               "Dùng đủ 9 dòng tín hiệu cho điểm cân bằng cao nhất (0,954). Một phản ví dụ đáng nhớ: chỉ dùng Gia tốc cơ thể + Con quay tuy ít lỗi Ngồi–Đứng nhất (35,3), nhưng lại làm tăng mạnh lỗi nhầm Ngồi sang Nằm (41,7 so với 10,3).")

    add_figure(doc, FIG_SWD / "swd_06_cnn_vs_handcrafted.png",
               "Hình 7. Xếp hạng 6 phương pháp trên cùng 9 người thi thật (trục bắt đầu từ 0%).")
    add_figure(doc, FIG_SWD / "swd_07_dynamic_vs_static_dumbbell.png",
               "Hình 8. Biểu đồ chấm nối so sánh từng hoạt động: CNN-B thắng Xuống cầu thang, SVM thắng Ngồi & Đứng.", width_in=5.5)

    # =========================================================================
    # PHẦN 6
    # =========================================================================
    add_h1(doc, "6. Bản đồ toàn bộ thư mục & Cách tự chạy kiểm chứng", page_break=True)
    add_p(doc, "Bảng dưới đây giúp bất kỳ ai mở kho mã lên cũng biết ngay từng thư mục và tệp dùng để làm gì:")

    add_bw_table(
        doc,
        headers=["Đường dẫn", "Vai trò trong dự án"],
        rows=[
            ["Dataset/UCI HAR Dataset/", "Bộ dữ liệu gốc công khai (30 người, 9 dòng Inertial Signals và 561 đặc trưng X_train/X_test)."],
            ["har_project/data.py, experiment.py, finalization.py", "Mã nguồn lõi Protocol 1.0: đọc dữ liệu, chia tách người, huấn luyện CNN-A/B/C, khóa SHA-256 và lệnh verify."],
            ["har_project/academic_v2.py", "Mã nguồn Protocol 2.0: huấn luyện SVM/Random Forest (E3), kiểm định McNemar/Wilcoxon (E4a), trích t-SNE & ECE (E5)."],
            ["notebooks/HAR_Research.ipynb", "Notebook hợp nhất toàn bộ nghiên cứu (44 ô), mặc định chế độ inspect chỉ đọc và xác minh."],
            ["results/", "Kho kết quả chính Protocol 1.0 đã khóa bất biến bằng protocol_lock.json (không chỉnh sửa)."],
            ["practical_results/sensor_study_v1/", "Kết quả 15 lượt khảo sát 5 nhóm cảm biến trên validation kèm answers.md và manifest.json."],
            ["results_academic_v2/", "Kết quả bảng CSV, 4 biểu đồ gốc và manifest SHA-256 của Protocol 2.0."],
            ["report/Bao_cao_HAR_CNN.docx & .pdf", "Báo cáo nghiên cứu khoa học 48 trang chuẩn Phụ lục 1–11 (đủ 22 bảng đen trắng và 12 hình)."],
            ["report/Slide_Thuyet_Trinh_HAR_CNN_20p.pptx", "Bộ 16 slide thuyết trình 20 phút phong cách Mint-Teal, ngôn ngữ đời thường kèm 16 Speaker Notes."],
            ["report/figures_swd/", "9 biểu đồ tiếng Việt vẽ theo chuẩn Storytelling with Data dùng đồng bộ trong báo cáo và slide."],
            ["docs/research/", "Hồ sơ phương pháp luận: protocol.md, protocol_v2.md, literature-matrix.md, presentation_story_20min.md."],
            ["tests/", "Bộ kiểm thử tự động (unit tests) xác minh chống rò rỉ dữ liệu, chuẩn hóa, khóa lock và Protocol 2.0."],
            [".agents/skills/storytelling-with-data/", "Skill Antigravity đóng gói trọn bộ 6 bài học từ sách Storytelling with Data để tái sử dụng lâu dài."],
        ],
        col_widths_cm=[5.6, 10.2],
    )

    add_h2(doc, "Các lệnh cơ bản để kiểm chứng trên máy")
    add_p(doc, "Mở PowerShell tại thư mục gốc dự án (sau khi đã tạo môi trường `.venv` với Python 3.12):")
    add_code(doc, "# 1. Kiểm chứng toàn vẹn Protocol 1.0 (không chạy lại test, chỉ đối chiếu SHA-256 & CSV)\n.\\.venv\\Scripts\\python.exe -m har_project verify\n\n# 2. Chạy kiểm thử tự động\n.\\.venv\\Scripts\\python.exe -m unittest discover -s tests -v\n\n# 3. Chạy lại bộ thực nghiệm Protocol 2.0 (lưu vào thư mục mới)\n.\\.venv\\Scripts\\python.exe -m har_project.academic_v2 --output results_academic_v2_check")

    # =========================================================================
    # PHẦN 7
    # =========================================================================
    add_h1(doc, "7. Từ điển thuật ngữ bình dân & 5 câu hỏi Q&A hay gặp nhất", page_break=True)
    add_p(doc, "Nếu bạn không học sâu về Khoa học dữ liệu, bảng dịch nhanh dưới đây giúp bạn đọc hiểu mọi con số trong dự án:")

    add_bw_table(
        doc,
        headers=["Thuật ngữ", "Nghĩa đời thường dễ hiểu"],
        rows=[
            ["1D CNN", "Mạng AI trượt 'kính lúp' dọc theo sóng cảm biến để tự nhận ra hoa văn chuyển động."],
            ["Rò rỉ dữ liệu (Data Leakage)", "Lỗi chia đề thi không sạch khiến máy 'học tủ' trước một phần đáp án, tạo điểm cao ảo."],
            ["Validation / Test", "Nhóm 4 người dùng để chọn máy tốt nhất / Nhóm 9 người giữ kín để chấm thi thật 1 lần."],
            ["Early Stopping / Overfitting", "Cho máy dừng học đúng lúc để tránh việc 'học vẹt' 17 người cũ mà quên cách đoán người mới."],
            ["Accuracy / Macro-F1", "Tỷ lệ đoán đúng chung trên mọi đoạn đo / Điểm trung bình công bằng cho cả 6 hoạt động."],
            ["Recall từng lớp", "Trong 100 lần người dùng thực sự làm việc X, máy nhận ra đúng bao nhiêu lần."],
            ["t-SNE (Embedding)", "Bản đồ 2 chiều minh họa 'góc nhìn bên trong của máy' — những gì máy thấy giống nhau sẽ đứng gần nhau."],
            ["ECE (Độ hiệu chỉnh tự tin)", "Đo xem mức tự tin máy báo có khớp với tỷ lệ đúng thật ngoài đời không (càng gần 0 càng tốt)."],
            ["McNemar / Wilcoxon", "Hai phép kiểm tra thống kê để xem sự chênh lệch giữa 2 mô hình là thật hay chỉ do ngẫu nhiên."],
            ["SHA-256 (protocol_lock)", "Dấu vân tay số giúp niêm phong tệp tin — chỉ cần sửa 1 ký tự là mã kiểm chứng sẽ báo lỗi ngay."],
        ],
        col_widths_cm=[4.8, 11.0],
    )

    add_h2(doc, "5 câu hỏi phản biện hay gặp nhất & Cách trả lời gọn, chắc")
    add_bullet(doc, "1. Vì sao CNN-B của nhóm (91,53%) thấp hơn bài gốc (94,79%–95,75%)? ",
               "Do 3 lý do minh bạch: (a) nhóm tách 4 người làm validation nên chỉ dùng 5.982 mẫu học (81% tập train gốc), "
               "(b) mạng của nhóm gọn nhẹ (36k tham số, max 50 vòng) thay vì mạng lớn + 5.000 vòng hoặc thêm biến đổi tần số tFFT, "
               "và (c) mức 91,53% nằm đúng mặt bằng 91%–92,5% của các 1D CNN cơ bản đánh giá sạch theo người trên UCI HAR.")
    add_bullet(doc, "2. SVM đạt 95,35% cao hơn CNN-B 91,53%, vậy dùng CNN có ý nghĩa gì? ",
               "Trên tập nhỏ (17 người học), 561 chỉ số thủ công có sẵn góc trọng lực nên tách tư thế tĩnh Ngồi–Đứng rất tốt. "
               "Nhưng CNN không cần ai thiết kế đặc trưng vẫn thắng SVM ở động tác di chuyển như Xuống cầu thang (98,3% vs 91,9%). "
               "Hướng tốt nhất là kết hợp cả hai (như tFFT+CNN hoặc thêm góc nghiêng vào mạng).")
    add_bullet(doc, "3. Vì sao kiểm định theo đoạn đo (McNemar p = 2,6e-14) khác với theo 9 người (Wilcoxon p = 0,25)? ",
               "Vì 2.947 đoạn đo chồng lấn 50% nên không độc lập hoàn toàn (dễ làm p-value rất nhỏ); còn ở mức 9 người, "
               "trên 3/9 người (ID 12, 20, 24) CNN-B vẫn ngang hoặc nhỉnh hơn SVM nên chưa đủ bằng chứng nói SVM thắng đồng đều trên mọi người.")
    add_bullet(doc, "4. Làm sao biết người ID 10 tụt xuống 71,9% không phải do gán nhãn sai? ",
               "Vì khi đưa chính dữ liệu của người ID 10 sang RBF-SVM (561 chỉ số), tỷ lệ đoán đúng vọt lên 90,14% (+18,3%). "
               "Nhãn của người này hoàn toàn nhất quán; vấn đề là biểu diễn của CNN gọn chưa đủ bất biến trước dáng vận động riêng của họ.")
    add_bullet(doc, "5. Dự án có ứng dụng ngay lên điện thoại bỏ túi quần được chưa? ",
               "Chưa. Toàn bộ dữ liệu mới chỉ thu khi đeo điện thoại cố định ở eo với 6 hoạt động chuẩn. "
               "Muốn làm sản phẩm thật cần thu thêm dữ liệu ở nhiều vị trí đặt máy (túi quần, tay, đồng hồ) và đo trực tiếp pin, độ trễ trên thiết bị.")

    OUT_DOCX.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUT_DOCX))
    print(f"Saved reader-friendly project guide to {OUT_DOCX}")
    print(f"Paragraphs: {len(doc.paragraphs)}, Tables: {len(doc.tables)}")


if __name__ == "__main__":
    main()
