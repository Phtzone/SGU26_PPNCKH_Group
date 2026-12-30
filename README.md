<div align="center">

# Nhận dạng Hoạt động Con người từ Cảm biến Điện thoại Thông minh bằng Mạng Nơ-ron Tích chập Một chiều (1D CNN)

**Nghiên cứu tái hiện có kiểm soát chống rò rỉ dữ liệu công trình Ronao & Cho (2016) trên bộ dữ liệu UCI HAR và đánh giá đối sánh mở rộng (Protocol 2.0)**

[![Python 3.12](https://img.shields.io/badge/Python-3.12-1f2937?style=flat-square)](requirements.txt)
[![TensorFlow 2.21.0](https://img.shields.io/badge/TensorFlow-2.21.0-1f2937?style=flat-square)](requirements.txt)
[![scikit-learn 1.9.1](https://img.shields.io/badge/scikit--learn-1.9.1-1f2937?style=flat-square)](requirements.txt)
[![UCI HAR Dataset](https://img.shields.io/badge/Dataset-UCI%20HAR-1f2937?style=flat-square)](https://archive.ics.uci.edu/dataset/240/human+activity+recognition+using+smartphones)
[![Integrity Verified](https://img.shields.io/badge/Verification-SHA--256%20%7C%2039%20Unit%20Tests-0f766e?style=flat-square)](results/protocol_lock.json)

**Khoa Toán - Ứng dụng · Trường Đại học Sài Gòn**  
*Học phần: Phương pháp nghiên cứu khoa học trong Khoa học dữ liệu*

[Tóm tắt](#1-tóm-tắt-nghiên-cứu) · [Hồ sơ tài liệu](#2-hồ-sơ-tài-liệu-nghiên-cứu) · [Phương pháp & Kiến trúc](#3-phương-pháp--kiến-trúc-mô-hình) · [Kết quả thực nghiệm](#4-kết-quả-thực-nghiệm) · [Phân tích chuyên sâu](#5-phân-tích-chuyên-sâu) · [Tái lập & Kiểm chứng](#6-cài-đặt-kiểm-chứng--tái-lập-thực-nghiệm) · [Cấu trúc kho lưu trữ](#7-cấu-trúc-kho-lưu-trữ) · [Giới hạn nghiên cứu](#8-giới-hạn-nghiên-cứu-threats-to-validity) · [Tài liệu tham khảo](#9-tài-liệu-tham-khảo)

</div>

---

## 1. Tóm tắt nghiên cứu

Kho lưu trữ này trình bày mã nguồn, giao thức thực nghiệm và hiện vật kiểm chứng cho nghiên cứu phân tích và **tái hiện một phần** mô hình mạng nơ-ron tích chập một chiều (**1D CNN**) của **Ronao & Cho (2016)** trong bài toán nhận dạng hoạt động con người (*Human Activity Recognition — HAR*) trên bộ dữ liệu công khai **UCI HAR** (Anguita et al., 2013). Toàn bộ quy trình được thiết kế theo kỷ luật chống rò rỉ dữ liệu nghiêm ngặt: phân hoạch **tách người dùng không giao nhau** (`17 / 4 / 9` người tương ứng `Fit-train / Validation / Test`), ước lượng tham số chuẩn hóa Z-score chỉ trên tập fit-train, lựa chọn mô hình hoàn toàn trên tập validation và khóa mã băm **SHA-256** ([protocol_lock.json](results/protocol_lock.json)) trước khi thực hiện đánh giá một đợt duy nhất trên tập test chính thức (`2.947` cửa sổ).

Bên cạnh thực nghiệm tái hiện kiến trúc (**Protocol 1.0**), nghiên cứu mở rộng sang **Protocol 2.0** trên cùng phân hoạch dữ liệu nhằm giải quyết bốn vấn đề thực nghiệm: (i) đối sánh trực tiếp giữa 1D CNN học từ 9 kênh tín hiệu quán tính thô với **Random Forest** và **RBF-SVM** trên 561 đặc trưng thủ công (`E3`); (ii) kiểm định giả thuyết thống kê ghép cặp ở mức cửa sổ (**McNemar**) và mức người dùng (**Wilcoxon signed-rank**) (`E4a`); (iii) phân tích không gian biểu diễn nội tại 128 chiều bằng **t-SNE** kết hợp đánh giá hiệu chuẩn xác suất qua **Expected Calibration Error — ECE** (`E5`); và (iv) khảo sát cắt bỏ 5 tổ hợp kênh cảm biến trên tập validation.

<div align="center">
  <img src="report/figures/smartphone_imu_setup.png" alt="Thiết lập thu thập tín hiệu IMU 50 Hz từ smartphone đeo tại eo" width="780"/>
  <br/>
  <sub><b>Hình 1.</b> Minh họa thiết lập thu thập tín hiệu quán tính 50 Hz (Gia tốc kế 3 trục và Con quay hồi chuyển 3 trục) từ điện thoại thông minh đeo tại eo trong bộ dữ liệu UCI HAR (Anguita et al., 2013).</sub>
</div>

---

## 2. Hồ sơ tài liệu nghiên cứu

| Hạng mục | Mô tả nội dung | Liên kết tệp |
|---|---|---|
| **Báo cáo nghiên cứu khoa học** | Báo cáo học thuật hoàn chỉnh (bản PDF biên dịch từ LaTeX, bản Word đồng bộ định dạng và mã nguồn LaTeX) | [PDF](report/Bao_cao_HAR_CNN.pdf) · [DOCX](report/Bao_cao_HAR_CNN.docx) · [LaTeX](report/latex/main.tex) |
| **Slide báo cáo học thuật** | Bộ 16 slide trình bày kết quả nghiên cứu (tỷ lệ 16:9), đính kèm 16 phần thuyết minh chi tiết trong Speaker Notes | [PPTX](report/Slide_Thuyet_Trinh_HAR_CNN_20p.pptx) |
| **Tài liệu hướng dẫn đọc hiểu** | Tài liệu diễn giải trực quan toàn bộ quy trình thực nghiệm, bảng thuật ngữ kỹ thuật và câu hỏi thảo luận | [DOCX](report/Huong_dan_Doc_hieu_Toan_bo_Du_an_HAR_CNN.docx) |
| **Đề cương nghiên cứu** | Đề cương xác lập mục tiêu, câu hỏi nghiên cứu và phạm vi tái hiện công trình Ronao & Cho (2016) | [DOCX](report/De_cuong_NCKH_HAR_CNN_Ronao_Cho.docx) |
| **Kịch bản trình bày & phản biện** | Dàn ý thuyết trình 20 phút (cấu trúc 15 phần) và 4 câu hỏi phản biện học thuật trọng tâm | [Markdown](docs/research/presentation_story_20min.md) |
| **Giao thức thực nghiệm** | Văn bản quy định trước quy tắc chia dữ liệu, tiêu chí chọn mô hình và quy trình mở rộng Protocol 2.0 | [Protocol 1.0](docs/research/protocol.md) · [Protocol 2.0](docs/research/protocol_v2.md) |
| **Notebook nghiên cứu hợp nhất** | Notebook tích hợp tiền xử lý, huấn luyện, xác minh chữ ký SHA-256 và khảo sát nhóm cảm biến | [Jupyter Notebook](notebooks/HAR_Research.ipynb) |

---

## 3. Phương pháp & Kiến trúc mô hình

### 3.1. Phân hoạch dữ liệu & Kiểm soát rò rỉ

Bộ dữ liệu **UCI HAR** gồm tín hiệu từ 30 tình nguyện viên thực hiện 6 hoạt động (`WALKING`, `WALKING_UPSTAIRS`, `WALKING_DOWNSTAIRS`, `SITTING`, `STANDING`, `LAYING`), thu ở tần số **50 Hz** và cắt thành các cửa sổ trượt **128 mẫu** (`2,56 giây`, độ chồng lấn **50%**). Mỗi cửa sổ tín hiệu thô có kích thước `128 × 9` gồm 3 kênh gia tốc tổng (`total_acc`), 3 kênh gia tốc thân thể (`body_acc`) và 3 kênh vận tốc góc (`body_gyro`).

| Tập dữ liệu | Số người dùng | Số cửa sổ | Quy tắc sử dụng trong giao thức |
|---|---:|---:|---|
| **Fit-train** | 17 | 5.982 | Ước lượng trung bình và độ lệch chuẩn Z-score theo kênh (`float64`, ngưỡng sàn $\sigma \ge 10^{-8}$), tối ưu trọng số và xác định lớp đa số cho baseline. |
| **Validation** | 4 (`ID 5, 11, 19, 26`) | 1.370 | Giám sát dừng sớm (`EarlyStopping` theo `val_loss`, `patience=8`, `restore_best_weights=True`), chọn kiến trúc CNN và chọn siêu tham số cho SVM / Random Forest. |
| **Test chính thức** | 9 | 2.947 | Đánh giá độc lập đúng **1 đợt duy nhất** sau khi đóng băng giao thức và trọng số trong `protocol_lock.json`. |

### 3.2. Đặc tả các mô hình đối sánh

| Mô hình | Đầu vào | Cấu trúc / Siêu tham số chính (chọn trên Validation) | Số tham số | Số lượt chạy |
|---|---|---|---:|---:|
| **Majority Prior** | Phân phối nhãn fit-train | Dự đoán hằng số lớp có tần suất cao nhất trên fit-train (`LAYING`) | — | 1 |
| **CNN-A** | Tín hiệu thô `128 × 9` | `Conv1D(64, k=5, same, ReLU) → MaxPool1D(2)` + khối phân loại chung* | 7.494 | 3 (`seed 42, 123, 2026`) |
| **CNN-B** *(chọn trước test)* | Tín hiệu thô `128 × 9` | `Conv1D(64, k=5) → MaxPool1D(2) → Conv1D(128, k=3)` + khối phân loại chung* | 36.294 | 3 (`seed 42, 123, 2026`) |
| **CNN-C** | Tín hiệu thô `128 × 9` | `Conv1D(64, k=5) → MaxPool1D(2) → Conv1D(128, k=3) × 2` + khối phân loại chung* | 85.574 | 3 (`seed 42, 123, 2026`) |
| **Random Forest** | 561 đặc trưng thủ công | `n_estimators=200`, `max_depth=20`, `min_samples_leaf=1` ([e3_validation_grid.csv](results_academic_v2/e3_validation_grid.csv)) | — | 3 (`seed 42, 123, 2026`) |
| **RBF-SVM** | 561 đặc trưng thủ công | Chuẩn hóa Z-score fit-train + kernel RBF, `C=50.0`, `gamma=0.001` ([e3_validation_grid.csv](results_academic_v2/e3_validation_grid.csv)) | — | 1 (tất định) |

<sub>*Khối phân loại chung của các mạng 1D CNN: `GlobalAveragePooling1D → Dense(64, ReLU) → Dropout(0.3) → Dense(6, Softmax)`; tối ưu hóa bằng `Adam(lr=0.001)`, hàm mất mát `sparse_categorical_crossentropy`, `batch_size=64`, tối đa `50` epoch. Tất cả các tầng `Conv1D` dùng `padding="same"` và hàm kích hoạt `ReLU`.</sub>

---

## 4. Kết quả thực nghiệm

### 4.1. Bảng kết quả tổng hợp trên tập Test chính thức (`N = 2.947` cửa sổ / `9` người dùng)

*Ghi chú: Các mô hình chạy đa hạt giống (`n = 3`) được báo cáo dưới dạng **trung bình ± độ lệch chuẩn mẫu** (`ddof=1`). Nguồn dữ liệu gốc: [metrics_summary.csv](results/metrics_summary.csv), [e3_test_summary.csv](results_academic_v2/e3_test_summary.csv).*

| Phương pháp | Biểu diễn đầu vào | Số lượt | Test Accuracy (%) | Test Macro-F1 | Lỗi `SITTING ↔ STANDING` TB | Tổng lỗi TB | Thời gian train TB (s) |
|---|---|---:|---:|---:|---:|---:|---:|
| Majority Prior (`LAYING`) | Fit-train prior | 1 | 18,22 | 0,0514 | — | 2.410,0 | 0,00 |
| CNN-A | 9 kênh tín hiệu thô | 3 | 90,69 ± 0,31 | 0,9082 ± 0,0030 | 198,0 | 274,3 | 29,41 |
| **CNN-B (Selected 1D CNN)** | **9 kênh tín hiệu thô** | **3** | **91,53 ± 0,45** | **0,9161 ± 0,0046** | **192,0** | **249,7** | **35,14** |
| CNN-C | 9 kênh tín hiệu thô | 3 | 91,26 ± 0,08 | 0,9127 ± 0,0009 | 186,7 | 257,7 | 71,79 |
| Random Forest | 561 đặc trưng thủ công | 3 | 92,03 ± 0,18 | 0,9187 ± 0,0018 | 109,7 | 235,0 | 9,27 |
| **RBF-SVM** | **561 đặc trưng thủ công** | **1** | **95,35** | **0,9528** | **78,0** | **137,0** | **2,34** |

<div align="center">
  <img src="results_academic_v2/figures/fig1_cnn_vs_handcrafted.png" alt="So sánh Accuracy và Macro-F1 trên tập test giữa 1D CNN và học máy cổ điển" width="840"/>
  <br/>
  <sub><b>Hình 2.</b> Đối sánh hiệu năng trên tập test chính thức (<code>N = 2.947</code>) giữa họ mô hình 1D CNN trên tín hiệu thô 9 kênh và các mô hình học máy trên 561 đặc trưng thủ công.</sub>
</div>

### 4.2. Kiểm định giả thuyết thống kê ghép cặp (Protocol 2.0 — E4a)

*Ghi chú: Kiểm định **McNemar** (hiệu chỉnh liên tục Yates, $\text{df}=1$) thực hiện trên `2.947` cặp dự đoán cửa sổ tại lượt chạy chính đã đăng ký trước (`seed=42` cho CNN/RF, tất định cho RBF-SVM). Kiểm định **Wilcoxon signed-rank** hai phía thực hiện trên `9` giá trị Accuracy trung bình theo từng người dùng test. Nguồn: [e4_statistical_tests.csv](results_academic_v2/e4_statistical_tests.csv).*

| Cặp đối sánh (`Mô hình A` vs `Mô hình B`) | Cặp bất đồng $(b, c)$ | Thống kê McNemar $\chi^2$ | $p$-value (McNemar) | $\Delta$ Accuracy người dùng TB | Thống kê Wilcoxon $W$ | $p$-value (Wilcoxon) |
|---|---:|---:|---:|---:|---:|---:|
| `CNN-B` vs `CNN-A` | (39, 40) | 0,00 | 1,0000 | +0,94% | 16,0 | 0,4961 |
| `CNN-B` vs `CNN-C` | (28, 38) | 1,23 | 0,2679 | +0,28% | 10,0 | 0,3125 |
| `CNN-B` vs `Random Forest` | (124, 151) | 2,46 | 0,1169 | −0,87% | 22,0 | 1,0000 |
| `CNN-B` vs `RBF-SVM` | (75, 203) | 58,02 | $2,60 \times 10^{-14}$ | −4,30% | 12,0 | 0,2500 |
| `RBF-SVM` vs `Random Forest` | (157, 56) | 46,95 | $7,29 \times 10^{-12}$ | +3,43% | 3,0 | 0,0195 |

---

## 5. Phân tích chuyên sâu

### 5.1. Ảnh hưởng của chiều sâu mạng tích chập (Giả thuyết H3)
Việc tăng độ sâu từ 2 tầng tích chập (`CNN-B`, 36.294 tham số) lên 3 tầng tích chập (`CNN-C`, 85.574 tham số — gấp `2,36×`) làm thời gian huấn luyện trung bình tăng gấp `2,04×` (`35,14s → 71,79s`) nhưng không cải thiện hiệu năng tổng quát hóa trên người dùng mới (`91,53%` so với `91,26%`). Cả kiểm định McNemar ($p = 0,2679$) lẫn Wilcoxon ($p = 0,3125$) đều xác nhận sự khác biệt giữa các biến thể chiều sâu 1D CNN trong không gian khảo sát không có ý nghĩa thống kê ở mức $\alpha = 0,05$.

### 5.2. Cấu trúc lỗi tư thế tĩnh và biến thiên liên cá nhân (Giả thuyết H2)
Phân rã ma trận nhầm lẫn của `CNN-B` chỉ ra hai đặc điểm cấu trúc bị che khuất bởi chỉ số Accuracy trung bình `91,53%`:
- **Tập trung lỗi ở cặp tư thế tĩnh:** Sự nhầm lẫn hai chiều giữa `SITTING` và `STANDING` chiếm **74,34%–78,42%** tổng số lỗi trên tập test qua cả ba hạt giống (`197/265`, `190/243` và `189/241` lỗi). Khi thiết bị đeo cố định tại eo, cả hai tư thế đều gần như không sinh ra dao động động học và có hướng trọng lực theo trục thẳng đứng tương đồng.
- **Phân hóa mạnh theo cá nhân (*inter-subject variability*):** Accuracy trung bình 3 seed của `CNN-B` trên 9 người dùng test trải rộng từ **71,88% (ID 10)** và **80,32% (ID 9)** đến **99,91% (ID 24)**.

### 5.3. Không gian biểu diễn t-SNE và hiệu chuẩn độ tự tin ECE (Thực nghiệm E5)
- **Cấu trúc hình học không gian đặc trưng:** Phép chiếu t-SNE từ vector đặc trưng 128 chiều tại tầng `GlobalAveragePooling1D` của `CNN-B` (`seed=42`) cho thấy bốn lớp (`WALKING`, `WALKING_UPSTAIRS`, `WALKING_DOWNSTAIRS`, `LAYING`) hình thành các cụm tách biệt rõ, trong khi hai lớp `SITTING` và `STANDING` chồng lấn trực tiếp trong không gian biểu diễn. Đồng thời, các cửa sổ của người dùng **ID 10** dịch chuyển có hệ thống ra vùng biên cụm (*domain/subject shift*).
- **Hiện tượng tự tin quá mức cục bộ (*overconfident errors*):** Mặc dù chỉ số `ECE` (10 bins) toàn cục đạt mức thấp (**0,0318** trung bình qua 3 seed: `0,0223`, `0,0413`, `0,0317`), riêng trên tập các mẫu dự đoán sai giữa `SITTING ↔ STANDING`, xác suất dự đoán cực đại trung bình của `CNN-B` vẫn cao từ **72,26%–77,81%**, trong đó **28,93%–46,84%** số lỗi có độ tự tin $\ge 80\%$ ([e5_confidence_summary.csv](results_academic_v2/e5_confidence_summary.csv)).

<div align="center">
  <img src="results_academic_v2/figures/fig3_cnn_b_tsne_embeddings.png" alt="Phép chiếu t-SNE không gian đặc trưng 128 chiều của CNN-B" width="840"/>
  <br/>
  <sub><b>Hình 3.</b> Phép chiếu t-SNE 2 chiều của vector đặc trưng 128 chiều tại tầng <code>GlobalAveragePooling1D</code> (<code>CNN-B, seed=42, N = 2.947</code>): (A) tô màu theo nhãn hoạt động thực tế; (B) phân bố lệch biên của người dùng <code>ID 10</code> so với <code>ID 24</code> và 7 người dùng còn lại.</sub>
</div>

### 5.4. Tính bổ trợ giữa Học biểu diễn từ tín hiệu thô và Đặc trưng thủ công (Giả thuyết H4)
- **Ưu thế trên hoạt động động có chu kỳ:** `CNN-B` học trực tiếp từ chuỗi thời gian 9 kênh đạt Recall ngang hoặc vượt các mô hình dùng 561 đặc trưng miền thời gian – tần số trên nhóm chuyển động; nổi bật nhất tại lớp `WALKING_DOWNSTAIRS` với Recall trung bình **98,33%**, vượt **RBF-SVM (91,90%)** và **Random Forest (87,70%)**.
- **Ưu thế của tri thức miền trên tư thế tĩnh ở cỡ mẫu nhỏ:** Với 17 người dùng huấn luyện, vector 561 đặc trưng thủ công (bao gồm các đặc trưng góc nghiêng vector trọng lực trung bình) giúp **RBF-SVM** cắt giảm **59,4%** số lỗi `SITTING ↔ STANDING` (`192,0 → 78,0`) và nâng Accuracy của người dùng **ID 10** từ **71,88% lên 90,14%** — cung cấp bằng chứng thực nghiệm rằng nhãn của `ID 10` đủ nhất quán để phân loại chính xác khi không gian đặc trưng bất biến tốt hơn với khác biệt cá nhân. Ở mức người dùng ($N = 9$), kiểm định Wilcoxon giữa `CNN-B` và `RBF-SVM` cho $p = 0,2500$ do `CNN-B` vẫn đạt Accuracy trung bình cao hơn trên 3/9 người dùng (`ID 12: 97,40% vs 96,56%`; `ID 20: 96,23% vs 93,50%`; `ID 24: 99,91% vs 99,21%`).

<div align="center">
  <img src="results_academic_v2/figures/fig2_error_comparison_sitting_standing.png" alt="So sánh Recall theo từng hoạt động giữa CNN-B, Random Forest và RBF-SVM" width="820"/>
  <br/>
  <sub><b>Hình 4.</b> Đối sánh Recall theo từng lớp hoạt động trên tập test chính thức giữa <code>CNN-B</code> (9 kênh tín hiệu thô), <code>Random Forest</code> và <code>RBF-SVM</code> (561 đặc trưng thủ công).</sub>
</div>

### 5.5. Khảo sát cắt bỏ nhóm kênh cảm biến (Validation `N = 1.370` / `4` người dùng)
Khảo sát `CNN-B × 3 seed` trên 5 tổ hợp kênh đầu vào ([validation_summary.csv](practical_results/sensor_study_v1/validation_summary.csv), [answers.md](practical_results/sensor_study_v1/answers.md)) ghi nhận:
- Tổ hợp đầy đủ **9 kênh (`all_9`)** đạt hiệu năng cao nhất (**Macro-F1 `0,9535 ± 0,0052`**, Accuracy `95,04% ± 0,63%`), vượt trội rõ so với chỉ dùng gia tốc tổng `total_acc` (`0,9162 ± 0,0206`) hoặc chỉ dùng con quay hồi chuyển `gyro` (`0,7696 ± 0,0071`).
- Tổ hợp 6 kênh **`body_acc + gyro`** (loại bỏ thành phần trọng lực trong `total_acc`) làm giảm lỗi `SITTING ↔ STANDING` xuống thấp nhất (`35,3` so với `50,3` của `all_9`), nhưng đồng thời mất thông tin định hướng trọng lực khiến lỗi nhầm `SITTING → LAYING` tăng mạnh (`41,7` so với `10,3`), kéo Macro-F1 tổng thể xuống `0,9306 ± 0,0054`.

---

## 6. Cài đặt, Kiểm chứng & Tái lập thực nghiệm

Môi trường tham chiếu đã kiểm chứng ([requirements.txt](requirements.txt)): **Python 3.12** (`3.12.13`), **TensorFlow 2.21.0**, **scikit-learn 1.9.1**, thực thi trên CPU.

### 6.1. Thiết lập môi trường & Kiểm chứng toàn vẹn

```powershell
# 1. Khởi tạo môi trường ảo và cài đặt phụ thuộc
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# 2. Xác minh chữ ký SHA-256 và đối chiếu lại toàn bộ chỉ số Protocol 1.0 từ tệp dự đoán đã khóa
.\.venv\Scripts\python.exe -m har_project verify

# 3. Chạy bộ 39 bài kiểm thử đơn vị (kiểm soát rò rỉ dữ liệu, khóa giao thức, notebook & Protocol 2.0)
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

### 6.2. Tái chạy độc lập toàn bộ thực nghiệm

Các lệnh dưới đây xuất kết quả vào thư mục riêng (`results_reproduction/`, `results_academic_v2_repro/`) để bảo toàn nguyên vẹn hiện vật gốc đã khóa trong `results/` và `results_academic_v2/`:

```powershell
# Tái chạy quy trình Protocol 1.0 (chuẩn bị dữ liệu -> huấn luyện -> khóa giao thức -> chấm test -> xác minh)
.\.venv\Scripts\python.exe -m har_project prepare  --output results_reproduction
.\.venv\Scripts\python.exe -m har_project train    --prepared results_reproduction/prepared/dataset.npz --output results_reproduction --models cnn_a cnn_b cnn_c
.\.venv\Scripts\python.exe -m har_project freeze   --output results_reproduction
.\.venv\Scripts\python.exe -m har_project evaluate --output results_reproduction
.\.venv\Scripts\python.exe -m har_project verify   --output results_reproduction

# Tái chạy quy trình Protocol 2.0 (E3: RF/SVM, E4a: McNemar/Wilcoxon, E5: t-SNE/ECE)
.\.venv\Scripts\python.exe -m har_project.academic_v2 --output results_academic_v2_repro

# Tái tạo bộ biểu đồ thuyết trình và tệp slide PowerPoint
.\.venv\Scripts\python.exe scripts/plot_swd_slide_figures.py
.\.venv\Scripts\python.exe scripts/build_presentation_pptx.py
```

*Lưu ý về tệp nhị phân lớn:* Theo cấu hình [.gitignore](.gitignore), các tệp `model.keras`, `checkpoint.keras`, `dataset.npz` và thư mục chạy nháp `notebook_runs/` không lưu trực tiếp trên Git. Khi sao chép kho lưu trữ sang máy mới, cần chạy chu trình `prepare` → `train` ở trên nếu muốn tái tạo đầy đủ trọng số mô hình cục bộ; riêng notebook [HAR_Research.ipynb](notebooks/HAR_Research.ipynb) hỗ trợ sẵn ba chế độ `RUN_MODE` gồm `"inspect"` (mặc định, đọc và kiểm chứng hiện vật có sẵn), `"smoke"` (chạy kiểm tra 1 epoch) và `"train"` (huấn luyện mới vào `notebook_runs/`).

---

## 7. Cấu trúc kho lưu trữ

```text
SGU26_PPNCKH_Group/
├── Dataset/                         # Dữ liệu gốc UCI HAR (tín hiệu quán tính 9 kênh & 561 đặc trưng)
├── Paper/                           # Tài liệu học thuật tham chiếu (Ronao & Cho 2016, bài tổng quan...)
├── har_project/                     # Gói mã nguồn thực nghiệm trung tâm
│   ├── data.py                      # Nạp dữ liệu 9 kênh, phân hoạch người dùng 17/4/9, chuẩn hóa Z-score
│   ├── experiment.py                # Định nghĩa kiến trúc & quy trình huấn luyện CNN-A, CNN-B, CNN-C
│   ├── finalization.py              # Đóng băng protocol_lock.json, chấm test một đợt & xác minh SHA-256
│   ├── academic_v2.py               # Thực nghiệm mở rộng Protocol 2.0 (E3, E4a, E5)
│   └── __main__.py                  # Giao diện dòng lệnh (prepare, train, freeze, evaluate, verify)
├── notebooks/
│   └── HAR_Research.ipynb           # Notebook tích hợp toàn bộ quy trình nghiên cứu & phân tích
├── tests/                           # 39 unit tests kiểm chứng tính đúng đắn & chống rò rỉ dữ liệu
├── results/                         # Hiện vật kết quả Protocol 1.0 đã khóa SHA-256
├── results_academic_v2/             # Bảng số liệu CSV, biểu đồ học thuật & manifest SHA-256 Protocol 2.0
├── practical_results/               # Kết quả khảo sát cắt bỏ 5 nhóm kênh cảm biến (sensor_study_v1)
├── docs/research/                   # Giao thức tiền đăng ký, ma trận tổng quan tài liệu & kịch bản báo cáo
├── report/
│   ├── Bao_cao_HAR_CNN.pdf / .docx  # Báo cáo nghiên cứu khoa học hoàn chỉnh
│   ├── Slide_Thuyet_Trinh_HAR_CNN_20p.pptx            # Bộ 16 slide báo cáo kèm thuyết minh
│   ├── Huong_dan_Doc_hieu_Toan_bo_Du_an_HAR_CNN.docx  # Tài liệu hướng dẫn đọc hiểu dự án
│   ├── De_cuong_NCKH_HAR_CNN_Ronao_Cho.docx           # Đề cương nghiên cứu khoa học
│   ├── latex/                       # Mã nguồn LaTeX của báo cáo (main.tex, chapters, frontmatter, bib)
│   ├── figures/                     # Hình minh họa hệ thống và biểu đồ kết quả Protocol 1.0
│   └── figures_swd/                 # Bộ 9 biểu đồ trực quan hóa phục vụ slide thuyết trình
└── scripts/                         # Mã nguồn tự động hóa xuất biểu đồ, định dạng báo cáo & tạo slide
```

---

## 8. Giới hạn nghiên cứu (Threats to Validity)

| Khía cạnh hiệu lực | Nội dung kiểm soát và giới hạn phạm vi diễn giải |
|---|---|
| **Hiệu lực nội tại (*Internal Validity*)** | Rủi ro rò rỉ dữ liệu được kiểm soát bằng phân hoạch tách người dùng không giao nhau `17/4/9`, chuẩn hóa chỉ ước lượng trên fit-train và khóa chữ ký SHA-256 trước khi đánh giá test; hiện vật `results/` được giữ bất biến trong suốt Protocol 2.0. |
| **Hiệu lực khái niệm (*Construct Validity*)** | Khi tăng số tầng từ `CNN-A` đến `CNN-C`, số lượng tham số và vùng tiếp nhận (*receptive field*) thay đổi đồng thời. Ngoài ra, các cửa sổ trượt chồng lấn 50% không độc lập thống kê với nhau, do đó giá trị $p$ của kiểm định McNemar ở mức cửa sổ cần được diễn giải thận trọng cùng kiểm định Wilcoxon ở mức người dùng. |
| **Hiệu lực kết luận thống kê (*Conclusion Validity*)** | Tập test chính thức gồm `9` người dùng (ngưỡng $p$ hai phía nhỏ nhất có thể đạt của kiểm định Wilcoxon signed-rank là $2^{-8} \approx 0,0039$) trên một phân hoạch cố định của UCI HAR; độ lệch chuẩn qua 3 seed phản ánh phương sai khởi tạo ngẫu nhiên, không thay thế cho kiểm định chéo lặp trên nhiều tập người dùng. |
| **Hiệu lực ngoại tại (*External Validity*)** | Thực nghiệm giới hạn trên dữ liệu thu từ smartphone đeo cố định tại eo với 6 hoạt động cơ bản trong điều kiện có giám sát; kết quả chưa khái quát hóa trực tiếp sang các vị trí mang thiết bị tự do (túi quần, cầm tay, đồng hồ thông minh) hoặc ràng buộc năng lượng và độ trễ trên vi điều khiển nhúng. |

---

## 9. Tài liệu tham khảo

1. Anguita, D., Ghio, A., Oneto, L., Parra, X., & Reyes-Ortiz, J. L. (2013). A Public Domain Dataset for Human Activity Recognition Using Smartphones. *Proceedings of the 21st European Symposium on Artificial Neural Networks, Computational Intelligence and Machine Learning (ESANN)*, 437–442.
2. Oluwalade, B., Neela, S., Wawira, J., Adejumo, T., & Purkayastha, S. (2021). Human Activity Recognition using Deep Learning Models on Smartphones and Smartwatches Sensor Data. *arXiv preprint* [arXiv:2103.03836](https://arxiv.org/abs/2103.03836).
3. Ordóñez, F. J., & Roggen, D. (2016). Deep Convolutional and LSTM Recurrent Neural Networks for Multimodal Wearable Activity Recognition. *Sensors*, 16(1), 115. https://doi.org/10.3390/s16010115
4. Ronao, C. A., & Cho, S.-B. (2016). Human activity recognition with smartphone sensors using deep learning neural networks. *Expert Systems with Applications*, 59, 235–244. https://doi.org/10.1016/j.eswa.2016.04.032
5. Zhang, S., Li, Y., Zhang, S., Shahabi, F., Xia, S., Deng, Y., & Alshurafa, N. (2022). Deep Learning in Human Activity Recognition with Wearable Sensors: A Review on Advances. *Sensors*, 22(4), 1476. https://doi.org/10.3390/s22041476

---

<div align="center">
  <sub>Khoa Toán - Ứng dụng · Trường Đại học Sài Gòn (SGU)</sub>
</div>
