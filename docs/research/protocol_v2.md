# Protocol 2.0 — Gói thực nghiệm học thuật bổ sung (E3, E4a, E5)

Phiên bản 2.0, lập ngày 29/11/2026 sau khi hoàn tất và khóa Protocol 1.0 (`results/protocol_lock.json`). Toàn bộ thư mục `results/` và các tệp được khóa trong Protocol 1.0 được **giữ nguyên bất biến**. Mọi kết quả, bảng số liệu và biểu đồ của Protocol 2.0 được xuất độc lập vào `results_academic_v2/`.

## 1. Mục tiêu và mạch câu chuyện học thuật

Gói bổ sung nhắm trực tiếp vào ba câu hỏi phản biện cốt lõi khi trình bày kết quả trong 20 phút:

| Mã | Câu hỏi phản biện cần giải quyết | Giả thuyết / Bằng chứng |
|---|---|---|
| **E3** | *1D CNN (91,53%) đứng ở đâu so với các thuật toán học máy cổ điển dùng 561 đặc trưng thủ công có sẵn?* | Kiểm chứng **H4**: so sánh CNN-B với **RBF-SVM** và **Random Forest** trên cùng split tách người (17 / 4 / 9) và cùng 2.947 cửa sổ test. |
| **E4a** | *Sự chênh lệch giữa các mô hình có ý nghĩa thống kê không, hay chỉ là biến động ngẫu nhiên?* | **McNemar's test** trên 2.947 cửa sổ test và **Wilcoxon signed-rank test** ghép cặp trên 9 người test, kèm diễn giải đúng giới hạn thống kê (cửa sổ chồng lấn 50% và cỡ mẫu $N=9$ người). |
| **E5** | *Bên trong mạng CNN-B, vì sao Ngồi–Đứng bị nhầm nhiều (74–78% lỗi) và người ID 10 tụt xuống 71,88%?* | Trích xuất embedding 128 chiều tại tầng `GlobalAveragePooling1D` của checkpoint `CNN-B` seed 42 đã khóa → chiếu **PCA + t-SNE** theo hoạt động và theo người dùng; đồng thời đo **Confidence** và **Expected Calibration Error (ECE)** của các ca dự đoán đúng và sai. |

## 2. Kiểm soát chống rò rỉ dữ liệu

- **Tách tập thống nhất:** Đọc đúng chỉ số chia tập từ `results/split.json` (Fit-train: 17 người / 5.982 cửa sổ; Validation: 4 người ID `5, 11, 19, 26` / 1.370 cửa sổ; Test: 9 người / 2.947 cửa sổ). Kiểm tra bằng mã rằng không có giao nhau giữa các nhóm người và nhãn `y` khớp tuyệt đối với `results/prepared/dataset.npz`.
- **Chuẩn hóa chỉ trên Fit-train:** Với 561 đặc trưng từ `X_train.txt` và `X_test.txt`, fit `StandardScaler` chỉ trên 5.982 mẫu Fit-train rồi biến đổi Validation và Test.
- **Lựa chọn siêu tham số chỉ bằng Validation:** Mọi cấu hình lưới (grid) của SVM và Random Forest chỉ được chấm và chọn theo **Macro-F1 validation** (hòa tới 4 chữ số thập phân thì ưu tiên mô hình đơn giản hơn: $C$ nhỏ hơn hoặc ít cây hơn). Chỉ cấu hình được chọn mới được chấm một lần duy nhất trên tập Test.
- **Bất biến Protocol 1.0:** Trước và sau khi chạy, kiểm tra `har_project.finalization.verify_results("results")` để bảo đảm không có tệp nào trong `results/` bị thay đổi.

## 3. Cấu hình chi tiết từng thí nghiệm

### 3.1. E3 — Baseline đặc trưng thủ công (561 đặc trưng)
- **RBF-SVM (`SVC(kernel="rbf")`)**:
  - Lưới tìm kiếm: $C \in \{0.1, 1.0, 10.0, 50.0\}$, $\gamma \in \{\text{"scale"}, 0.001\}$.
  - Tính tất định (deterministic) trên cùng dữ liệu huấn luyện → 1 lượt chính thức cho cấu hình được chọn.
- **Random Forest (`RandomForestClassifier`)**:
  - Lưới tìm kiếm: `n_estimators` $\in \{100, 200\}$, `max_depth` $\in \{\text{None}, 20\}$ (chọn cấu hình trên validation bằng seed 42).
  - Sau khi chọn cấu hình tối ưu trên validation, huấn luyện và đánh giá trên cả 3 seed `(42, 123, 2026)` giống Protocol 1.0 và báo cáo Mean ± Sample SD (`ddof=1`) trên Test.

### 3.2. E4a — Kiểm định thống kê ghép cặp
- **McNemar's test (mức cửa sổ, $N = 2.947$):**
  - Với hai mô hình A và B trên cùng 2.947 cửa sổ test, đếm $b$ (A đúng, B sai) và $c$ (A sai, B đúng).
  - Nếu $b + c < 25$, dùng kiểm định nhị thức chính xác hai phía (`binomtest`); ngược lại dùng thống kê $\chi^2$ hiệu chỉnh liên tục Edwards: $\chi^2 = \frac{(|b - c| - 1)^2}{b + c}$ với bậc tự do 1.
  - So sánh `CNN-B (seed 42)` với `CNN-A (seed 42)`, `CNN-C (seed 42)`, `RBF-SVM` và `Random Forest (seed 42)`.
  - **Giới hạn diễn giải bắt buộc nêu rõ:** Do cửa sổ trượt chồng lấn 50%, 2.947 cửa sổ không hoàn toàn độc lập thống kê; p-value của McNemar nên được xem là tín hiệu so sánh mức cửa sổ, không thay thế kiểm định mức người dùng.
- **Wilcoxon signed-rank test (mức người dùng, $N = 9$ người test):**
  - So sánh ghép cặp Accuracy theo từng người test (dùng trung bình qua 3 seed cho CNN-A/B/C và Random Forest; giá trị đơn cho RBF-SVM).
  - **Giới hạn diễn giải bắt buộc nêu rõ:** Với $N = 9$, giá trị p hai phía nhỏ nhất có thể đạt được là $2 / 2^9 \approx 0.0039$, độ mạnh kiểm định (statistical power) hạn chế.

### 3.3. E5 — Không gian đặc trưng & độ hiệu chỉnh xác suất
- **Trích xuất embedding:** Nạp chỉ-đọc checkpoint `results/runs/cnn_b_seed42/model.keras` (đã đối chiếu SHA-256 trong `protocol_lock.json`), lấy đầu ra tầng `GlobalAveragePooling1D` (128 chiều) trên `x_test` đã chuẩn hóa từ `results/prepared/dataset.npz`.
- **Giảm chiều trực quan:** `PCA(n_components=30, random_state=42)` → `TSNE(n_components=2, perplexity=35, init="pca", learning_rate="auto", random_state=42)`.
- **Độ tự tin và ECE:** Tính từ xác suất softmax đã lưu sẵn trong `results/runs/cnn_b_seed*/test_predictions.csv` (10 khoảng đều trên $[0, 1]$), tách riêng ba nhóm: (1) dự đoán đúng, (2) nhầm lẫn Ngồi↔Đứng, (3) các lỗi khác.

## 4. Đầu ra bắt buộc trong `results_academic_v2/`

- `e3_validation_grid.csv`: Toàn bộ kết quả tìm kiếm lưới trên validation của SVM và RF.
- `e3_test_summary.csv` & `e3_test_per_run.csv`: Bảng đối chiếu thống nhất (Majority, CNN-A/B/C, RBF-SVM, Random Forest).
- `e3_svm_test_predictions.csv`, `e3_rf_seed*_test_predictions.csv`: Dự đoán từng cửa sổ để tái kiểm chứng.
- `e4_statistical_tests.csv`: Bảng kết quả McNemar's test và Wilcoxon signed-rank test.
- `e5_confidence_summary.csv`: Bảng Confidence & ECE qua 3 seed CNN-B.
- `figures/`:
  1. `fig1_cnn_vs_handcrafted.png`: So sánh tổng thể 1D CNN vs 561 đặc trưng thủ công (Accuracy & Macro-F1).
  2. `fig2_error_comparison_sitting_standing.png`: Đối chiếu Recall từng hoạt động giữa CNN-B và RBF-SVM (làm rõ ai giải quyết tốt hơn Ngồi–Đứng).
  3. `fig3_cnn_b_tsne_embeddings.png`: Không gian đặc trưng 128 chiều của CNN-B (Panel A: 6 hoạt động; Panel B: Subject shift ID 10 vs ID 24).
  4. `fig4_cnn_b_confidence_calibration.png`: Phân bố độ tự tin khi dự đoán đúng vs nhầm Ngồi↔Đứng và đường cong hiệu chỉnh (Reliability diagram).
- `manifest.json`: Lưu SHA-256 của toàn bộ đầu ra và tham chiếu `protocol_lock.json` của Protocol 1.0.
