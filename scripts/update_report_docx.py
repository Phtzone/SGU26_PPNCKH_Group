"""Update report/Bao_cao_HAR_CNN.docx with Protocol 2.0 (E3, E4a, E5) results, tables, and figures.

Preserves all existing styles, headers, footers, and Protocol 1.0 content.
"""
from copy import deepcopy
from pathlib import Path

import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.shared import Inches

ROOT = Path(__file__).resolve().parents[1]
DOCX_PATH = ROOT / "report" / "Bao_cao_HAR_CNN.docx"
FIG_V2 = ROOT / "results_academic_v2" / "figures"


def insert_paragraph_before(anchor_p, text="", style=None, align=None):
    """Insert a new paragraph immediately before anchor_p with optional style and alignment."""
    p = anchor_p.insert_paragraph_before(text)
    if style is not None:
        p.style = style
    if align is not None:
        p.alignment = align
    return p


def insert_figure_before(anchor_p, image_path, caption_text, width_inches=5.78):
    """Insert a centered figure + native Figure label caption immediately before anchor_p."""
    img_p = insert_paragraph_before(anchor_p, "", style="Figure label", align=WD_ALIGN_PARAGRAPH.CENTER)
    img_p.add_run().add_picture(str(image_path), width=Inches(width_inches))
    cap_p = insert_paragraph_before(anchor_p, caption_text, style="Figure label", align=WD_ALIGN_PARAGRAPH.CENTER)
    return img_p, cap_p


def insert_styled_table_before(doc, anchor_p, template_table, headers, rows, caption_text, source_text):
    """Insert caption, a table cloned from template_table's XML styling, and a Source line before anchor_p."""
    insert_paragraph_before(anchor_p, caption_text, style="Table caption")

    ncols = len(headers)
    tbl = doc.add_table(rows=1 + len(rows), cols=ncols)
    # Copy tblPr from template table so borders, layout, and look match 100%
    if template_table._tbl.tblPr is not None:
        old_pr = tbl._tbl.tblPr
        new_pr = deepcopy(template_table._tbl.tblPr)
        tbl._tbl.replace(old_pr, new_pr)

    # Template cell properties for header and body
    tmpl_hdr_tcPr = template_table.rows[0].cells[0]._tc.tcPr
    tmpl_body_tcPr = template_table.rows[1].cells[0]._tc.tcPr

    def fill_row(row_cells, values, is_header=False):
        for ci, val in enumerate(values):
            cell = row_cells[ci]
            src_tcPr = tmpl_hdr_tcPr if is_header else tmpl_body_tcPr
            if src_tcPr is not None:
                cloned = deepcopy(src_tcPr)
                # Remove fixed width so Word auto-fits cleanly across different column counts
                for tcW in cloned.findall("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}tcW"):
                    cloned.remove(tcW)
                if cell._tc.tcPr is not None:
                    cell._tc.replace(cell._tc.tcPr, cloned)
                else:
                    cell._tc.insert(0, cloned)
            p = cell.paragraphs[0]
            p.text = ""
            run = p.add_run(str(val))
            run.bold = is_header

    fill_row(tbl.rows[0].cells, headers, is_header=True)
    for ri, rdata in enumerate(rows):
        fill_row(tbl.rows[ri + 1].cells, rdata, is_header=False)

    # Move newly created table XML right before anchor_p
    anchor_p._p.addprevious(tbl._tbl)
    insert_paragraph_before(anchor_p, source_text, style="Source line")
    return tbl


def find_paragraph(doc, prefix):
    for i, p in enumerate(doc.paragraphs):
        if p.text.strip().startswith(prefix):
            return p
    raise ValueError(f"Paragraph starting with {prefix!r} not found")


def find_paragraph_after(doc, prefix):
    paras = doc.paragraphs
    for i, p in enumerate(paras):
        if p.text.strip().startswith(prefix):
            return paras[i + 1]
    raise ValueError(f"Paragraph after {prefix!r} not found")


def main():
    doc = docx.Document(str(DOCX_PATH))

    # Avoid double-patching if already updated
    if any("Protocol 2.0" in p.text for p in doc.paragraphs):
        print("Bao_cao_HAR_CNN.docx already contains Protocol 2.0 updates; skipping to avoid duplication.")
        return

    template_table = doc.tables[16]  # Table 5.6 (clean 4-col table)

    # 1. Update Abstract (Tóm tắt)
    p_abs2 = find_paragraph(doc, "Trên 2.947 cửa sổ của chín người giữ lại")
    p_abs2.text = (
        "Trên 2.947 cửa sổ của chín người giữ lại, CNN-B đạt Accuracy 91,53% và Macro-F1 0,9161 trung bình qua ba seed. "
        "Baseline lớp phổ biến nhất đạt 18,22% và 0,0514. Ngồi và đứng là cặp nhầm lẫn hai chiều nhiều nhất (74,3%–78,4% tổng lỗi), "
        "còn Accuracy theo người dao động từ 71,88% (ID 10) đến 99,91% (ID 24). Trong khảo sát khám phá năm nhóm tín hiệu, đầu vào đủ chín kênh "
        "có Macro-F1 validation cao nhất (0,9535). Ở giai đoạn bổ sung học thuật (Protocol 2.0) trên cùng cách chia tách người, CNN-B đạt hiệu quả "
        "ngang ngửa Random Forest (92,03%) và vượt trội trên hoạt động xuống cầu thang (Recall 98,33% so với 91,90% của RBF-SVM), nhưng thấp hơn "
        "RBF-SVM trên 561 đặc trưng thủ công (95,35%) do đặc trưng thủ công tách tư thế tĩnh tốt hơn trên tập dữ liệu nhỏ. Phân tích t-SNE tầng "
        "GlobalAveragePooling1D và độ hiệu chỉnh xác suất (ECE 0,0318) làm rõ vùng chồng lấn ngồi–đứng và hiện tượng dịch chuyển phân bố ở người ID 10."
    )

    # 2. Add abbreviations (ECE, RF) after SVM
    p_after_svm = find_paragraph_after(doc, "SVM")
    insert_paragraph_before(p_after_svm, "RF\tRừng ngẫu nhiên (Random Forest)", style="TOC entry")
    insert_paragraph_before(p_after_svm, "ECE\tSai số hiệu chỉnh kỳ vọng (Expected Calibration Error)", style="TOC entry")

    # 3. Update static TOC entries for Chapter 5
    p_toc56 = find_paragraph(doc, "5.6 Đối chiếu giả thuyết")
    insert_paragraph_before(
        p_toc56,
        "5.6 Đánh giá bổ sung Protocol 2.0: Đặc trưng thủ công, kiểm định và không gian đặc trưng\t27",
        style="TOC entry",
    )
    p_toc56.text = "5.7 Đối chiếu giả thuyết, Threats to Validity và phản biện\t30"

    # 4. Update Chapter 1.5 (H4 status)
    p_h34 = find_paragraph(doc, "H3 khảo sát sự thay đổi kết quả giữa ba cấu hình")
    p_h34.text = (
        "H3 khảo sát sự thay đổi kết quả giữa ba cấu hình. Việc thêm tầng tích chập làm thay đổi đồng thời số tham số "
        "và phần tín hiệu mà mỗi đặc trưng có thể quan sát. Vì vậy, kết quả E2 mô tả ba cấu hình đã thử và được kiểm chứng thêm "
        "bằng kiểm định thống kê ghép cặp. Đề cương còn nêu H4 về khả năng cạnh tranh của CNN với SVM; giả thuyết này được kiểm chứng "
        "trong gói thực nghiệm bổ sung Protocol 2.0 (E3) bằng RBF-SVM và Random Forest trên 561 đặc trưng thủ công theo đúng cùng cách chia tách người."
    )

    # 5. Update Chapter 4.1 (mention Protocol 2.0)
    p_42 = find_paragraph(doc, "4.2 Quy trình và công cụ")
    insert_paragraph_before(
        p_42,
        "Sau khi hoàn tất và khóa bất biến Protocol 1.0 trong thư mục results/, nhóm bổ sung gói thực nghiệm học thuật Protocol 2.0 "
        "(docs/research/protocol_v2.md, lưu độc lập tại results_academic_v2/) gồm ba thành phần: E3 đối chiếu với RBF-SVM và Random Forest "
        "trên 561 đặc trưng tính sẵn (chọn siêu tham số chỉ bằng validation trên cùng split 17/4/9), E4a kiểm định thống kê ghép cặp "
        "(McNemar mức cửa sổ và Wilcoxon mức người dùng), và E5 giải phẫu không gian đặc trưng 128 chiều tại tầng GlobalAveragePooling1D "
        "kèm độ hiệu chỉnh xác suất (ECE) từ checkpoint CNN-B đã khóa.",
        style="Normal",
    )

    # 6. Insert new Section 5.6 (Protocol 2.0) right before old 5.6
    p_old_56 = find_paragraph(doc, "5.6 Đối chiếu giả thuyết và phản biện")
    p_old_56.text = "5.7 Đối chiếu giả thuyết, Threats to Validity và phản biện"

    # Renumber old Table 5.7 caption -> Table 5.10
    p_old_t57 = find_paragraph(doc, "Bảng 5.7. Mức độ hỗ trợ các giả thuyết")
    p_old_t57.text = "Bảng 5.10. Mức độ hỗ trợ các giả thuyết"

    # Build Section 5.6 before p_old_56
    insert_paragraph_before(
        p_old_56,
        "5.6 Đánh giá bổ sung Protocol 2.0: Đặc trưng thủ công (E3), kiểm định thống kê (E4a) và không gian đặc trưng (E5)",
        style="Heading 2",
    )
    insert_paragraph_before(
        p_old_56,
        "Để nâng cao tính chặt chẽ học thuật mà không làm thay đổi bất kỳ hiện vật nào của Protocol 1.0, nhóm triển khai gói "
        "Protocol 2.0 trên đúng cùng phân hoạch tách người (17 fit-train / 4 validation / 9 test) và cùng 2.947 cửa sổ test chính thức. "
        "Toàn bộ kết quả và dấu kiểm tra SHA-256 được lưu độc lập tại results_academic_v2/.",
        style="Normal",
    )

    # 5.6.1 E3
    insert_paragraph_before(p_old_56, "So sánh với đặc trưng thủ công 561 chiều (E3 — kiểm chứng H4)", style="Heading 3")
    insert_paragraph_before(
        p_old_56,
        "Hai mô hình học máy cổ điển là RBF-SVM và Random Forest được huấn luyện trên 561 đặc trưng tính sẵn (X_train.txt), "
        "chuẩn hóa StandardScaler chỉ fit trên 5.982 mẫu fit-train và chọn siêu tham số hoàn toàn bằng Macro-F1 validation "
        "(RBF-SVM chọn C = 50, gamma = 0,001; Random Forest chọn 200 cây, max_depth = 20, đánh giá trên cùng ba seed 42, 123, 2026).",
        style="Normal",
    )
    insert_styled_table_before(
        doc,
        p_old_56,
        template_table,
        headers=["Phương pháp", "Đầu vào", "Accuracy test", "Macro-F1 test", "Lỗi ngồi–đứng TB", "Train TB"],
        rows=[
            ["Lớp phổ biến nhất", "Fit-train prior", "18,22%", "0,0514", "—", "0,00s"],
            ["CNN-A (3 seed)", "9 kênh thô", "90,69% ± 0,31", "0,9082 ± 0,0030", "198,0", "29,41s"],
            ["CNN-B (3 seed)", "9 kênh thô", "91,53% ± 0,45", "0,9161 ± 0,0046", "192,0", "35,14s"],
            ["CNN-C (3 seed)", "9 kênh thô", "91,26% ± 0,08", "0,9127 ± 0,0009", "186,7", "71,79s"],
            ["Random Forest (3 seed)", "561 đặc trưng", "92,03% ± 0,18", "0,9187 ± 0,0018", "109,7", "9,27s"],
            ["RBF-SVM", "561 đặc trưng", "95,35%", "0,9528", "78,0", "2,34s"],
        ],
        caption_text="Bảng 5.7. Đối chiếu 1D CNN (9 kênh thô) và học máy cổ điển (561 đặc trưng thủ công) trên 2.947 cửa sổ test",
        source_text="Nguồn dữ liệu results_academic_v2/e3_test_summary.csv và results/metrics_summary.csv",
    )
    insert_paragraph_before(
        p_old_56,
        "So sánh theo từng hoạt động cho thấy sự bổ trợ rõ nét giữa hai hướng tiếp cận. Ở nhóm hoạt động chuyển động, CNN-B học trực tiếp "
        "từ tín hiệu thô đạt hiệu quả ngang ngửa hoặc vượt trội đặc trưng thủ công — nổi bật ở lớp xuống cầu thang với Recall 98,33%, "
        "cao hơn cả RBF-SVM (91,90%) và Random Forest (87,70%). Ngược lại, ở nhóm tư thế tĩnh, 561 đặc trưng thủ công (chứa sẵn các góc "
        "so với vector trọng lực và thống kê miền tần số) giúp RBF-SVM cắt giảm gần 60% lỗi ngồi–đứng (từ 192 xuống 78 lỗi), nâng Recall "
        "lớp ngồi từ 76,71% lên 90,43%, lớp đứng từ 82,89% lên 93,80%, đồng thời nâng Accuracy người ID 10 từ 71,88% lên 90,14%.",
        style="Normal",
    )
    insert_figure_before(
        p_old_56,
        FIG_V2 / "fig1_cnn_vs_handcrafted.png",
        "Hình 5.6. So sánh Accuracy và Macro-F1 trên test giữa 1D CNN (9 kênh thô) và học máy cổ điển (561 đặc trưng thủ công).",
    )
    insert_figure_before(
        p_old_56,
        FIG_V2 / "fig2_error_comparison_sitting_standing.png",
        "Hình 5.7. So sánh Recall từng hoạt động trên test giữa CNN-B, Random Forest và RBF-SVM, làm nổi bật sự khác biệt giữa hoạt động động và tĩnh.",
    )

    # 5.6.2 E4a
    insert_paragraph_before(p_old_56, "Kiểm định thống kê ghép cặp (E4a)", style="Heading 3")
    insert_paragraph_before(
        p_old_56,
        "Nhóm áp dụng kiểm định McNemar hai phía trên cùng 2.947 cửa sổ test (dùng lượt chính seed 42) và kiểm định Wilcoxon signed-rank "
        "ghép cặp trên Accuracy trung bình theo chín người test. Bảng 5.8 tổng hợp kết quả kiểm định.",
        style="Normal",
    )
    insert_styled_table_before(
        doc,
        p_old_56,
        template_table,
        headers=["Cặp so sánh (A vs B)", "McNemar (b / c)", "McNemar p", "Chênh TB theo người", "Wilcoxon p (N=9)"],
        rows=[
            ["CNN-B vs CNN-A", "39 / 40", "1,0000", "+0,94 điểm %", "0,4961"],
            ["CNN-B vs CNN-C", "28 / 38", "0,2679", "+0,28 điểm %", "0,3125"],
            ["CNN-B vs Random Forest", "124 / 151", "0,1169", "−0,87 điểm %", "1,0000"],
            ["CNN-B vs RBF-SVM", "75 / 203", "2,60 × 10⁻¹⁴", "−4,30 điểm %", "0,2500"],
            ["RBF-SVM vs Random Forest", "157 / 56", "7,29 × 10⁻¹²", "+3,43 điểm %", "0,0195"],
        ],
        caption_text="Bảng 5.8. Kết quả kiểm định thống kê ghép cặp mức cửa sổ (McNemar) và mức người dùng (Wilcoxon)",
        source_text="Nguồn dữ liệu results_academic_v2/e4_statistical_tests.csv",
    )
    insert_paragraph_before(
        p_old_56,
        "Kết quả kiểm định khẳng định hai điểm quan trọng: (1) chênh lệch giữa CNN-A, CNN-B, CNN-C và Random Forest không có ý nghĩa thống kê "
        "ở cả mức cửa sổ lẫn mức cá nhân, cho thấy việc tăng độ sâu CNN không mang lại cải thiện chắc chắn trên dữ liệu nhỏ; (2) RBF-SVM vượt "
        "CNN-B rất rõ ở mức cửa sổ (p = 2,60 × 10⁻¹⁴), nhưng ở mức người dùng (N = 9) Wilcoxon cho p = 0,25 do sự vượt trội không đồng đều "
        "giữa các cá nhân (trên ID 12, 20 và 24, CNN-B đạt 97,40%, 96,23% và 99,91%, ngang hoặc cao hơn RBF-SVM). Cần lưu ý rằng cửa sổ chồng "
        "lấn 50% làm giảm tính độc lập của McNemar, còn cỡ mẫu N = 9 giới hạn độ mạnh thống kê của Wilcoxon (p tối thiểu xấp xỉ 0,0039).",
        style="Normal",
    )

    # 5.6.3 E5
    insert_paragraph_before(p_old_56, "Không gian đặc trưng t-SNE và độ hiệu chỉnh xác suất (E5)", style="Heading 3")
    insert_paragraph_before(
        p_old_56,
        "Để quan sát trực tiếp cơ chế sai số bên trong mô hình, nhóm trích xuất vector đặc trưng 128 chiều tại tầng GlobalAveragePooling1D "
        "của checkpoint CNN-B seed 42 đã khóa trên toàn bộ 2.947 cửa sổ test, sau đó chiếu xuống 2D bằng PCA(30) + t-SNE (Hình 5.8). "
        "Bốn hoạt động đi bộ, lên cầu thang, xuống cầu thang và nằm tách thành bốn cụm rõ rệt, trong khi ngồi và đứng chồng lấn trực tiếp "
        "vào nhau. Ở khung hình theo người dùng, ID 24 (99,91%) nằm gọn tại tâm các cụm, còn ID 10 (71,88%) bị dịch chuyển ra rìa và rơi vào "
        "vùng giao giữa ngồi và đứng (subject/domain shift).",
        style="Normal",
    )
    insert_figure_before(
        p_old_56,
        FIG_V2 / "fig3_cnn_b_tsne_embeddings.png",
        "Hình 5.8. Không gian đặc trưng 128 chiều của CNN-B (seed 42) chiếu bằng t-SNE: (A) phân bố sáu hoạt động và (B) dịch chuyển phân bố ở ID 10 so với ID 24.",
    )
    insert_styled_table_before(
        doc,
        p_old_56,
        template_table,
        headers=["Seed CNN-B", "ECE (10 bins)", "Độ tự tin khi đúng", "Độ tự tin khi nhầm Ngồi↔Đứng", "% lỗi Ngồi↔Đứng tự tin ≥ 80%"],
        rows=[
            ["42", "0,0223", "93,86%", "72,26%", "28,93%"],
            ["123", "0,0413", "97,37%", "77,81%", "46,84%"],
            ["2026", "0,0317", "96,80%", "73,32%", "29,10%"],
        ],
        caption_text="Bảng 5.9. Sai số hiệu chỉnh (ECE) và độ tự tin dự đoán của CNN-B qua ba seed trên tập test",
        source_text="Nguồn dữ liệu results_academic_v2/e5_confidence_summary.csv",
    )
    insert_paragraph_before(
        p_old_56,
        "Phân tích độ hiệu chỉnh xác suất (Bảng 5.9 và Hình 5.9) cho thấy ECE trung bình qua ba seed đạt 0,0318. Tuy độ tự tin trung bình "
        "ở các dự đoán đúng đạt 93,9%–97,4%, nhưng khi nhầm lẫn ngồi↔đứng, CNN-B vẫn giữ độ tự tin trung bình 72,3%–77,8%, trong đó "
        "28,9%–46,8% số lỗi có xác suất dự đoán từ 80% trở lên (overconfident errors). Điều này cho thấy không thể chỉ đặt ngưỡng softmax "
        "đơn giản để lọc bỏ hoàn toàn lỗi tư thế tĩnh.",
        style="Normal",
    )
    insert_figure_before(
        p_old_56,
        FIG_V2 / "fig4_cnn_b_confidence_calibration.png",
        "Hình 5.9. Phân bố độ tự tin khi dự đoán đúng so với nhầm ngồi↔đứng và biểu đồ hiệu chỉnh (Reliability Diagram) của CNN-B seed 42.",
    )

    # 7. Update Hypotheses Table (was Table 17 before inserting 3 new tables; find by header)
    hyp_table = None
    for t in doc.tables:
        if t.rows[0].cells[0].text.strip() == "Giả thuyết":
            hyp_table = t
            break
    if hyp_table is None:
        raise ValueError("Hypotheses table not found")

    # Update H2, H3, H4 rows
    hyp_table.rows[2].cells[1].text = "Chiếm 74,3%–78,4% tổng lỗi qua cả ba seed CNN-B; thể hiện rõ bằng vùng chồng lấn trên t-SNE."
    hyp_table.rows[2].cells[2].text = "Được hỗ trợ mạnh bởi cả ma trận nhầm lẫn và không gian đặc trưng."
    hyp_table.rows[3].cells[1].text = "CNN-B có trung bình test cao nhất (91,53%), nhưng McNemar (p ≥ 0,27) và Wilcoxon (p ≥ 0,31) chưa cho thấy ý nghĩa thống kê."
    hyp_table.rows[3].cells[2].text = "Có khác biệt mô tả và chi phí huấn luyện, nhưng tăng độ sâu chưa cải thiện có ý nghĩa thống kê."
    hyp_table.rows[4].cells[1].text = "Protocol 2.0 (E3): CNN-B ngang Random Forest (92,03%, p = 0,117) và vượt SVM ở xuống cầu thang (98,33% vs 91,90%), nhưng thấp hơn RBF-SVM (95,35%) trên tổng thể."
    hyp_table.rows[4].cells[2].text = "Được kiểm chứng: CNN cạnh tranh tốt ở hoạt động động nhưng thua đặc trưng thủ công 561 chiều ở tư thế tĩnh trên dữ liệu nhỏ."

    # 8. Upgrade "Giới hạn và bài học phương pháp" -> Threats to Validity
    p_lim_head = find_paragraph(doc, "Giới hạn và bài học phương pháp")
    p_lim_body = find_paragraph_after(doc, "Giới hạn và bài học phương pháp")
    p_lim_head.text = "Giới hạn (Threats to Validity) và bài học phương pháp"
    p_lim_body.text = (
        "Xét theo bốn khía cạnh hợp lệ của nghiên cứu thực nghiệm: "
        "(1) Tính hợp lệ nội tại (Internal Validity) được bảo vệ chặt bằng chia tách theo người, chuẩn hóa fit-train, khóa protocol_lock.json "
        "SHA-256 trước test và giữ bất biến Protocol 1.0 khi triển khai Protocol 2.0; "
        "(2) Tính hợp lệ cấu trúc (Construct Validity) chịu ảnh hưởng khi tăng số lớp CNN đồng thời thay đổi số tham số và trường tiếp nhận, "
        "cũng như cửa sổ chồng lấn 50% làm giảm tính độc lập của kiểm định McNemar; "
        "(3) Tính hợp lệ kết luận (Conclusion Validity) bị giới hạn bởi cỡ mẫu chín người test (độ mạnh thống kê của Wilcoxon thấp) và một phân hoạch cố định; "
        "(4) Tính hợp lệ ngoại tại (External Validity) giới hạn ở UCI HAR (30 người, đeo smartphone tại eo), chưa kiểm chứng trên túi quần, "
        "đồng hồ thông minh hay đo tiêu thụ pin và độ trễ trên thiết bị thực tế."
    )

    # 9. Update Chapter 6.1 & 6.2
    p_c6_conc = find_paragraph(doc, "Khảo sát cảm biến bổ sung cho thấy đủ chín kênh đạt Macro-F1 validation cao nhất")
    p_c6_conc.text = (
        "Khảo sát cảm biến bổ sung cho thấy đủ chín kênh đạt Macro-F1 validation cao nhất (0,9535), còn tổ hợp gia tốc cơ thể với vận tốc góc "
        "có ít lỗi ngồi–đứng nhất nhưng tăng nhầm lẫn sang lớp nằm. Trong gói bổ sung học thuật Protocol 2.0 trên đúng cùng tập test, "
        "CNN-B đạt hiệu quả ngang ngửa Random Forest (92,03%) và vượt trội trên hoạt động chuyển động (xuống cầu thang Recall 98,33% so với 91,90% "
        "của RBF-SVM), nhưng thấp hơn RBF-SVM trên 561 đặc trưng thủ công (95,35%) do đặc trưng thủ công mã hóa sẵn hình học trọng lực cho tư thế tĩnh. "
        "Không gian đặc trưng t-SNE và chỉ số ECE (0,0318) xác nhận lỗi ngồi–đứng và suy giảm ở ID 10 bắt nguồn từ chồng lấn biểu diễn và dịch chuyển "
        "phân bố cá nhân, kèm hiện tượng dự đoán sai với độ tự tin cao."
    )

    p_c6_dev2 = find_paragraph(doc, "Một phép thử tiếp theo có thể đặt SVM dùng 561 đặc trưng tính sẵn")
    p_c6_dev2.text = (
        "Protocol 2.0 đã hoàn tất đối chiếu trực tiếp với RBF-SVM và Random Forest trên 561 đặc trưng tính sẵn theo cùng phân hoạch tách người. "
        "Bước tiếp theo có thể xây dựng các kiến trúc lai kết hợp đặc trưng miền tần số hoặc hình học trọng lực với 1D CNN (như tFFT+CNN), "
        "đồng thời thực hiện ablation 6/9 kênh trên một phân hoạch kiểm thử độc lập để cô lập tác động của thành phần gia tốc tổng."
    )

    p_c6_end = find_paragraph(doc, "Các hướng trên là đề xuất nghiên cứu tiếp.")
    p_c6_end.text = (
        "Các hướng trên là đề xuất nghiên cứu tiếp. Kết quả của báo cáo hiện tại bao quát đầy đủ sáu hoạt động UCI HAR, ba cấu hình CNN (Protocol 1.0), "
        "khảo sát năm biểu diễn tín hiệu trên validation, và gói đối chiếu học thuật Protocol 2.0 (RBF-SVM, Random Forest, kiểm định thống kê, t-SNE và ECE)."
    )

    # 10. Update Appendix A Table (add Protocol 2.0 & presentation story rows)
    app_table = doc.tables[-1]
    new_appendix_rows = [
        ("Protocol 2.0 và kịch bản thuyết trình 20 phút", "docs/research/protocol_v2.md, docs/research/presentation_story_20min.md"),
        ("Mã thực nghiệm bổ sung (E3, E4a, E5) và kiểm thử", "har_project/academic_v2.py, tests/test_academic_v2.py"),
        ("Kết quả Protocol 2.0, 4 hình bổ sung và dấu kiểm tra", "results_academic_v2/ (e3/e4/e5 CSV, figures/, manifest.json)"),
    ]
    tmpl_a_tcPr = app_table.rows[1].cells[0]._tc.tcPr
    for label, loc in new_appendix_rows:
        row = app_table.add_row()
        for ci, val in enumerate((label, loc)):
            cell = row.cells[ci]
            if tmpl_a_tcPr is not None:
                cloned = deepcopy(tmpl_a_tcPr)
                for tcW in cloned.findall("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}tcW"):
                    cloned.remove(tcW)
                if cell._tc.tcPr is not None:
                    cell._tc.replace(cell._tc.tcPr, cloned)
                else:
                    cell._tc.insert(0, cloned)
            cell.paragraphs[0].text = val

    doc.save(str(DOCX_PATH))
    print(f"Successfully updated {DOCX_PATH}")
    print(f"Total paragraphs: {len(doc.paragraphs)}, Total tables: {len(doc.tables)}")


if __name__ == "__main__":
    main()
