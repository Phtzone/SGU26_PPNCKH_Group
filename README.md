# Nhận dạng hoạt động con người từ cảm biến điện thoại thông minh bằng mạng 1D CNN

> **Trường Đại học Sài Gòn — Khoa Toán - Ứng dụng**  
> Đồ án môn **Phương pháp nghiên cứu khoa học trong Khoa học dữ liệu**

Dự án phân tích công trình nền tảng của **Ronao & Cho (2016)**, triển khai **tái hiện một phần** mạng nơ-ron tích chập một chiều (1D CNN) trên bộ dữ liệu **UCI HAR**, đồng thời mở rộng đánh giá học thuật chuyên sâu (**Protocol 2.0**) gồm: đối chiếu sòng phẳng với 561 đặc trưng thủ công (**Random Forest** & **RBF-SVM**), kiểm định thống kê ghép cặp (**McNemar** & **Wilcoxon**), giải phẫu không gian đặc trưng (**t-SNE 128 chiều** & **ECE**) và khảo sát 5 nhóm tín hiệu cảm biến.

Toàn bộ kết quả chính được kiểm soát chặt chống rò rỉ dữ liệu, khóa bằng mã băm **SHA-256** trước khi chấm tập test và có thể tái kiểm chứng độc lập.

![Minh họa thiết bị smartphone đeo tại eo 50 Hz cùng Gia tốc kế và Con quay hồi chuyển 3 trục](report/figures/smartphone_imu_setup.png)

---

## Hồ sơ nộp & tài liệu đọc nhanh

| Tài liệu | Nội dung | Tệp |
|---|---|---|
| **Báo cáo nghiên cứu khoa học** | 48 trang chuẩn Phụ lục 1–11, 22 bảng đen trắng, 12 hình chuẩn *Storytelling with Data* | [Word (.docx)](report/Bao_cao_HAR_CNN.docx) · [PDF (.pdf)](report/Bao_cao_HAR_CNN.pdf) |
| **Slide thuyết trình 20 phút** | 16 slide Mint-Teal (16:9), ngôn ngữ đời thường dễ hiểu + đủ 16 Speaker Notes | [PowerPoint (.pptx)](report/Slide_Thuyet_Trinh_HAR_CNN_20p.pptx) |
| **Cẩm nang đọc hiểu dự án** | Giải thích toàn bộ dự án bằng ngôn ngữ bình dân, kèm từ điển thuật ngữ & Q&A | [Word (.docx)](report/Huong_dan_Doc_hieu_Toan_bo_Du_an_HAR_CNN.docx) |
| **Kịch bản nói & Q&A 20 phút** | Lời dẫn từng phút theo giọng kể tự sự điềm tĩnh + 4 câu hỏi phản biện | [presentation_story_20min.md](docs/research/presentation_story_20min.md) |
| **Notebook nghiên cứu hợp nhất** | Trình bày trực tiếp từ tiền xử lý, `model.fit()`, kiểm chứng đến khảo sát cảm biến | [HAR_Research.ipynb](notebooks/HAR_Research.ipynb) |

---

## Tóm tắt kết quả thực nghiệm (Test chính thức: 2.947 cửa sổ / 9 người mới)

### 1. Bảng đối chiếu thống nhất (Protocol 1.0 + Protocol 2.0)

| Phương pháp | Biểu diễn đầu vào | Số lượt | Accuracy test | Macro-F1 test | Lỗi Ngồi ↔ Đứng TB | Thời gian train TB |
|---|---|---:|---:|---:|---:|---:|
| Baseline đoán 1 lớp (`LAYING`) | Fit-train prior | 1 | 18,22% | 0,0514 | — | 0,00s |
| CNN-A (7.494 tham số) | 9 kênh tín hiệu thô | 3 | 90,69% ± 0,31 | 0,9082 ± 0,0030 | 198,0 | 29,41s |
| **CNN-B (36.294 tham số — chọn trước test)** | **9 kênh tín hiệu thô** | **3** | **91,53% ± 0,45** | **0,9161 ± 0,0046** | **192,0** | **35,14s** |
| CNN-C (85.574 tham số) | 9 kênh tín hiệu thô | 3 | 91,26% ± 0,08 | 0,9127 ± 0,0009 | 186,7 | 71,79s |
| Random Forest (200 cây, depth 20) | 561 đặc trưng thủ công | 3 | 92,03% ± 0,18 | 0,9187 ± 0,0018 | 109,7 | 9,27s |
| **RBF-SVM ($C=50, \gamma=0,001$)** | **561 đặc trưng thủ công** | **1** | **95,35%** | **0,9528** | **78,0** | **2,34s** |

*Các giá trị CNN và Random Forest là **trung bình ± độ lệch chuẩn mẫu** (`ddof=1`) qua 3 seed `42, 123, 2026`. Nguồn số liệu: [metrics_summary.csv](results/metrics_summary.csv), [e3_test_summary.csv](results_academic_v2/e3_test_summary.csv) và [e4_statistical_tests.csv](results_academic_v2/e4_statistical_tests.csv).*

![Xếp hạng 6 phương pháp trên tập test chính thức](report/figures_swd/swd_06_cnn_vs_handcrafted.png)

### 2. Bốn phát hiện cốt lõi

1. **Tăng độ sâu CNN không tự động tốt hơn (H3):** `CNN-C` nặng gấp 2,4 lần và chạy chậm gấp đôi `CNN-B` nhưng điểm không tăng. Kiểm định ghép cặp giữa `CNN-B` với `CNN-A` (`McNemar p = 1,00`, `Wilcoxon p = 0,50`) và `CNN-C` (`McNemar p = 0,27`, `Wilcoxon p = 0,31`) đều **không có ý nghĩa thống kê**.
2. **Hai điểm mù phía sau con số 91,53% (H2):**
   - Cặp **Ngồi ↔ Đứng** chiếm **74,3%–78,4%** tổng số lỗi qua cả 3 seed CNN-B (`197, 190, 189` lỗi hai chiều).
   - Accuracy trên 9 người test phân hóa rất mạnh từ **71,88% (ID 10)** đến **99,91% (ID 24)**.
3. **Giải phẫu hộp đen (E5 — t-SNE & ECE):**
   - Chiếu vector 128 chiều tại tầng `GlobalAveragePooling1D` bằng t-SNE cho thấy 4 hoạt động (`Đi bộ`, `Lên cầu thang`, `Xuống cầu thang`, `Nằm`) tách cụm rất sạch, trong khi **Ngồi và Đứng chồng lấn trực tiếp**, còn **ID 10** bị dịch lệch ra rìa cụm (*subject shift*).
   - `ECE` trung bình 3 seed là **0,0318**; tuy nhiên khi **nhầm Ngồi ↔ Đứng**, độ tự tin trung bình của CNN-B vẫn đạt **72,3%–77,8%**, với **28,9%–46,8%** số lỗi có xác suất **≥ 80%** (*overconfident errors*).
4. **Sự bổ trợ giữa Học sâu & Đặc trưng thủ công (H4):**
   - Trên hoạt động chuyển động có chu kỳ rõ, 1D CNN học thẳng từ sóng thô đạt hiệu quả ngang ngửa hoặc vượt đặc trưng thủ công — nổi bật ở **Xuống cầu thang** với Recall **98,33%** > RBF-SVM (**91,90%**) > Random Forest (**87,70%**).
   - Trên tư thế tĩnh ở tập dữ liệu nhỏ (17 người fit-train), 561 đặc trưng thủ công (chứa sẵn góc so với trọng lực) giúp **RBF-SVM** giảm gần **60%** lỗi Ngồi ↔ Đứng (`192 → 78`) và kéo chính **ID 10** từ **71,88% → 90,14%** (chứng minh nhãn của ID 10 nhất quán). Ở mức 9 người dùng, `Wilcoxon p = 0,25` do trên 3/9 người (`ID 12, 20, 24`) CNN-B vẫn ngang hoặc nhỉnh hơn SVM.

![Biểu đồ chấm nối so sánh CNN-B và RBF-SVM trên 6 hoạt động](report/figures_swd/swd_07_dynamic_vs_static_dumbbell.png)

### 3. Khảo sát khám phá 5 nhóm cảm biến (Validation 4 người)

Thí nghiệm bổ sung chạy `CNN-B` × 3 seed trên 5 tổ hợp kênh đầu vào ([answers.md](practical_results/sensor_study_v1/answers.md)):
- **Đủ 9 kênh (`all_9`)** đạt Macro-F1 validation cao nhất (**0,9535 ± 0,0052**); chỉ gia tốc tổng đạt **0,9162**; chỉ con quay đạt **0,7696**.
- **Phản ví dụ đáng chú ý:** `body_acc + gyro` (6 kênh) tuy ít lỗi Ngồi–Đứng nhất (**35,3** so với **50,3** của `all_9`), nhưng lại tăng nhầm **Ngồi → Nằm** (**41,7** so với **10,3**) làm Macro-F1 tổng giảm xuống **0,9306**.

---

## Dữ liệu, kiểm soát rò rỉ & kiến trúc

Bộ dữ liệu [UCI HAR](https://archive.ics.uci.edu/dataset/240/human+activity+recognition+using+smartphones) gồm 30 người thực hiện 6 hoạt động với smartphone đeo tại eo (tần số **50 Hz**, cửa sổ **128 mẫu = 2,56 giây**, chồng lấn **50%**).

| Tập | Số người | Số cửa sổ | Vai trò |
|---|---:|---:|---|
| **Fit-train** | 17 | 5.982 | Fit chuẩn hóa Z-score (`float64`, $\sigma \ge 10^{-8}$), cập nhật trọng số, chọn baseline |
| **Validation** | 4 (`ID 5, 11, 19, 26`) | 1.370 | Early stopping (`val_loss`, patience 8) và lựa chọn mô hình trước test |
| **Test chính thức** | 9 | 2.947 | Chấm điểm cuối đúng **1 đợt duy nhất** sau khi khóa `protocol_lock.json` |

- **Kiến trúc 1D CNN:**
  - `CNN-A`: `Conv1D(64, k=5) → MaxPool(2)`
  - `CNN-B`: `Conv1D(64, k=5) → MaxPool(2) → Conv1D(128, k=3)`
  - `CNN-C`: `Conv1D(64, k=5) → MaxPool(2) → Conv1D(128, k=3) → Conv1D(128, k=3)`
  - Phần phân loại chung: `GlobalAveragePooling1D → Dense(64, ReLU) → Dropout(0.3) → Dense(6, Softmax)`, tối ưu bằng `Adam(lr=0.001)`, batch size `64`, tối đa `50` epoch.

---

## Cài đặt, kiểm chứng & tái chạy

Môi trường tham chiếu: **Python 3.12**, **TensorFlow 2.21.0**, **scikit-learn 1.9.1** (chạy trên CPU).

```powershell
# Tạo môi trường ảo và cài đặt thư viện
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Xác minh kết quả đã khóa & chạy kiểm thử

```powershell
# Xác minh toàn vẹn Protocol 1.0 (SHA-256 + tính lại chỉ số từ CSV, không chạy lại test)
.\.venv\Scripts\python.exe -m har_project verify

# Chạy toàn bộ unit tests (dữ liệu, chống rò rỉ, lock, notebook và Protocol 2.0)
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

### Tái chạy thực nghiệm vào thư mục mới (không ghi đè `results/` gốc)

```powershell
# Protocol 1.0 đầy đủ vào thư mục độc lập
.\.venv\Scripts\python.exe -m har_project prepare  --output results_reproduction
.\.venv\Scripts\python.exe -m har_project train    --prepared results_reproduction/prepared/dataset.npz --output results_reproduction --models cnn_a cnn_b cnn_c
.\.venv\Scripts\python.exe -m har_project freeze   --output results_reproduction
.\.venv\Scripts\python.exe -m har_project evaluate --output results_reproduction
.\.venv\Scripts\python.exe -m har_project verify   --output results_reproduction

# Protocol 2.0 (E3: SVM/RF, E4a: McNemar/Wilcoxon, E5: t-SNE & ECE)
.\.venv\Scripts\python.exe -m har_project.academic_v2 --output results_academic_v2_repro

# Xuất lại 9 biểu đồ tiếng Việt chuẩn Storytelling with Data & bộ 16 Slide
.\.venv\Scripts\python.exe scripts/plot_swd_slide_figures.py
.\.venv\Scripts\python.exe scripts/build_presentation_pptx.py
```

### Chạy bằng Jupyter Notebook
Mở [notebooks/HAR_Research.ipynb](notebooks/HAR_Research.ipynb) bằng kernel `.venv/Scripts/python.exe`:
- `RUN_MODE = "inspect"` *(mặc định)*: Đọc, xác minh và trình bày toàn bộ kết quả mà không huấn luyện lại.
- `RUN_MODE = "smoke"`: Chạy thử nhanh 1 epoch vào `notebook_runs/`.
- `RUN_MODE = "train"`: Huấn luyện lại các mô hình theo `MODELS` và `SEEDS` vào thư mục mới dưới `notebook_runs/`.

*(Lưu ý: các tệp nặng như `model.keras`, `dataset.npz` và `notebook_runs/` nằm trong `.gitignore`; cần có đủ hiện vật cục bộ nếu chạy `verify` toàn phần trên máy khác.)*

---

## Cấu trúc kho dự án

```text
SGU26_PPNCKH_Group/
├── Dataset/                         # Dữ liệu UCI HAR gốc
├── Paper/                           # Các bài báo tham khảo (Ronao & Cho 2016, review...)
├── har_project/
│   ├── data.py                      # Đọc 9 kênh, chia tách người 17/4/9, chuẩn hóa fit-train
│   ├── experiment.py                # Định nghĩa & huấn luyện CNN-A/B/C (validation only)
│   ├── finalization.py              # Khóa protocol_lock.json, chấm test 1 đợt & verify
│   ├── academic_v2.py               # Protocol 2.0: E3 (SVM/RF), E4a (McNemar/Wilcoxon), E5 (t-SNE/ECE)
│   └── __main__.py                  # Giao diện CLI (prepare/train/freeze/evaluate/verify)
├── notebooks/
│   └── HAR_Research.ipynb           # Notebook hợp nhất toàn bộ quy trình nghiên cứu
├── tests/                           # Bộ unit tests cho Protocol 1.0, Protocol 2.0 và notebook
├── results/                         # Kết quả Protocol 1.0 đã khóa SHA-256 (bất biến)
├── practical_results/               # Khảo sát khám phá 5 nhóm cảm biến (sensor_study_v1)
├── results_academic_v2/             # Kết quả CSV, 4 biểu đồ gốc & manifest SHA-256 Protocol 2.0
├── report/
│   ├── Bao_cao_HAR_CNN.docx / .pdf  # Báo cáo khoa học 48 trang chuẩn Phụ lục 1–11
│   ├── Slide_Thuyet_Trinh_HAR_CNN_20p.pptx  # Bộ 16 slide thuyết trình 20 phút + Speaker Notes
│   ├── Huong_dan_Doc_hieu_Toan_bo_Du_an_HAR_CNN.docx  # Cẩm nang đọc hiểu cho mọi người
│   ├── figures/                     # Hình báo cáo gốc & hình thiết bị smartphone_imu_setup.png
│   └── figures_swd/                 # 9 biểu đồ tiếng Việt chuẩn Storytelling with Data
├── docs/research/                   # protocol.md, protocol_v2.md, literature-matrix, kịch bản 20p
├── scripts/                         # Các script xuất biểu đồ SWD, cập nhật báo cáo & tạo slide
└── .agents/skills/
    └── storytelling-with-data/      # Skill Antigravity đóng gói 6 bài học Storytelling with Data
```

---

## Phạm vi diễn giải (Threats to Validity)

- **Internal Validity:** Kiểm soát chặt bằng tách người tuyệt đối `17/4/9`, chuẩn hóa chỉ trên fit-train và khóa SHA-256 trước khi đánh giá test; giữ nguyên bất biến `results/` khi thực hiện Protocol 2.0.
- **Construct Validity:** Tăng số tầng CNN đồng thời thay đổi số tham số và trường tiếp nhận; cửa sổ chồng lấn 50% làm các mẫu test không độc lập hoàn toàn trong kiểm định McNemar.
- **Conclusion Validity:** Tập test có 9 người ($p$ tối thiểu của Wilcoxon hai phía $\approx 0,0039$) và một phân hoạch cố định; độ lệch chuẩn qua 3 seed phản ánh biến động khởi tạo chứ không thay thế đánh giá chéo nhiều nhóm người.
- **External Validity:** Dữ liệu giới hạn ở smartphone đeo cố định tại eo với 6 hoạt động; chưa kiểm chứng trên túi quần, đồng hồ thông minh hay đo pin/độ trễ thực tế.

---

## Tài liệu tham khảo

1. Anguita, D., Ghio, A., Oneto, L., Parra, X., & Reyes-Ortiz, J. L. (2013). *A Public Domain Dataset for Human Activity Recognition Using Smartphones*. ESANN, 437–442.
2. Oluwalade, B., Neela, S., Wawira, J., Adejumo, T., & Purkayastha, S. (2021). *Human Activity Recognition using Deep Learning Models on Smartphones and Smartwatches Sensor Data*. arXiv:2103.03836v1.
3. Ordóñez, F. J., & Roggen, D. (2016). *Deep Convolutional and LSTM Recurrent Neural Networks for Multimodal Wearable Activity Recognition*. Sensors, 16(1), 115. [DOI: 10.3390/s16010115](https://doi.org/10.3390/s16010115).
4. Ronao, C. A., & Cho, S.-B. (2016). *Human activity recognition with smartphone sensors using deep learning neural networks*. Expert Systems with Applications, 59, 235–244. [DOI: 10.1016/j.eswa.2016.04.032](https://doi.org/10.1016/j.eswa.2016.04.032).
5. Zhang, S., et al. (2022). *Deep Learning in Human Activity Recognition with Wearable Sensors: A Review on Advances*. Sensors, 22(4), 1476. [DOI: 10.3390/s22041476](https://doi.org/10.3390/s22041476).
