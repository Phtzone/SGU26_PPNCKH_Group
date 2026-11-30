# Kịch bản thuyết trình 20 phút — Giọng kể tự sự, điềm tĩnh (phong cách 2coffee.dev)

Kịch bản này dùng toàn bộ số liệu đã xác minh từ **Protocol 1.0** (`results/`), **Khảo sát cảm biến** (`practical_results/sensor_study_v1/`) và **Protocol 2.0** (`results_academic_v2/`), nhưng được viết lại theo giọng kể **chân thật, điềm tĩnh, bớt lên gân** — như một người trực tiếp làm kỹ thuật ngồi chia sẻ lại những gì mình đã chạy, đã vấp và đã rút ra.

---

## Mạch câu chuyện (15 slide — 20 phút)

> **Ý cốt lõi để mang theo suốt 20 phút:**
> *"Mọi thứ nghe qua tưởng đơn giản: lấy tín hiệu cảm biến, ném vào 1D CNN, ra hơn 91% là xong. Nhưng phải nói thật, chỉ khi ngồi mở từng bảng lỗi, soi vào bên trong không gian đặc trưng và đặt nó cạnh 561 đặc trưng thủ công, nhóm mới thấy rõ đâu là chỗ CNN làm rất tốt, và đâu là giới hạn thật sự của nó."*

---

### Slide 1 — Trang bìa *(0:00 – 1:00)*
- **Lời nói gợi ý:**
  > *"Xin chào quý Thầy Cô và các bạn. Bây giờ hầu như ai cũng mang theo một chiếc điện thoại bên người, và bên trong nó lúc nào cũng có sẵn gia tốc kế với con quay hồi chuyển. Câu hỏi nghe có vẻ quen thuộc là: liệu mình có thể dùng một mạng học sâu 1D CNN gọn nhẹ để đọc thẳng tín hiệu đó và nhận ra người dùng đang đi bộ, leo cầu thang, hay ngồi yên — kể cả với **người hoàn toàn mới** chưa từng xuất hiện lúc huấn luyện hay không? Trong 20 phút tới, nhóm không chỉ mang lên đây một vài con số Accuracy, mà muốn kể lại trung thực quá trình làm thực nghiệm: chỗ nào chạy ổn, chỗ nào vấp, và nhóm đã tự kiểm chứng lại như thế nào."*

### Slide 2 — Đặt vấn đề & Bài gốc Ronao & Cho (2016) *(1:00 – 2:30)*
- **Lời nói gợi ý:**
  > *"Để có điểm tựa rõ ràng, nhóm bám theo công trình của Ronao và Cho năm 2016 trên bộ dữ liệu UCI HAR — gồm 30 người thực hiện 6 hoạt động với cửa sổ dài 2,56 giây ở tần số 50 Hz. Trong bài gốc, tác giả đạt 94,79% với CNN+MLP, 95,75% khi thêm biến đổi tần số tFFT, và 94,61% với SVM trên 561 đặc trưng thủ công.*
  > *Nhưng phải nói thật ngay từ đầu: nhóm không nhận đây là bản sao chép nguyên si bài báo gốc. Nhóm dùng 9 kênh tín hiệu có sẵn của UCI HAR, xây kiến trúc 1D CNN gọn hơn với GlobalAveragePooling và Adam. Mục tiêu không phải là cố ép số cho bằng 95,75%, mà là trả lời 5 câu hỏi rất thực tế: CNN học được gì, nó hay sai ở đâu, sâu hơn có tốt hơn không, và khi đặt cạnh đặc trưng thủ công trên cùng một sân chơi thì kết quả ra sao?"*

### Slide 3 — Lộ trình 4 chặng điều tra *(2:30 – 3:45)*
- **Lời nói gợi ý:**
  > *"Toàn bộ quá trình làm việc của nhóm đi qua đúng 4 chặng như trên hình. Chặng 1 lo phần nền: giữ dữ liệu sạch, không rò rỉ. Chặng 2 là Protocol 1.0: chạy 3 kiến trúc CNN-A, B, C, khóa mã băm SHA-256 trước khi chấm tập test đúng một lần. Đến chặng 3, kết quả chung nhìn tưởng ổn, nhưng mở chi tiết ra thì thấy hai điểm mù rất rõ: lỗi Ngồi–Đứng và người ID 10. Và chính hai nghi vấn đó dẫn sang chặng 4 — Protocol 2.0: soi vào bên trong mạng bằng t-SNE, đo độ tự tin ECE, rồi đặt đối chiếu thẳng với Random Forest và RBF-SVM. Nguyên tắc nhóm giữ suốt từ đầu đến cuối là: không sửa đè lên `results/` cũ."*

### Slide 4 — Kỷ luật chống rò rỉ dữ liệu *(3:45 – 5:15)*
- **Lời nói gợi ý:**
  > *"Bình thường nếu thấy một bộ dữ liệu có hơn 10.000 cửa sổ, phản xạ dễ nhất là chia ngẫu nhiên 80/20 rồi huấn luyện. Nhưng với UCI HAR, các cửa sổ trượt chồng lấn nhau tới 50%. Chia ngẫu nhiên kiểu đó thì nửa sau cửa sổ này nằm ở train, nửa đầu cửa sổ kế bên lại nằm ở test — mô hình dễ dàng đạt 98–99% ảo.*
  > *Vì vậy nhóm tách cứng theo người: 17 người để học trọng số (5.982 cửa sổ), 4 người cố định làm validation (ID 5, 11, 19, 26), và giữ nguyên 9 người test chính thức (2.947 cửa sổ). Chuẩn hóa z-score cũng chỉ tính trên 17 người fit-train. Trước khi chạm vào tập test, toàn bộ dữ liệu, mã nguồn và 9 checkpoint đều được khóa bằng `protocol_lock.json` có mã băm SHA-256. Đó không phải là cách làm nhàn nhất, nhưng giúp nhóm chắc chắn rằng mình không tự lừa mình bằng con số."*

### Slide 5 — Ba kiến trúc CNN-A / B / C *(5:15 – 6:20)*
- **Lời nói gợi ý:**
  > *"Về mô hình, nhóm giữ cố định phần đầu ra gồm GlobalAveragePooling, Dense 64, Dropout 0,3 và Softmax 6 lớp, chỉ thay đổi dần số tầng tích chập: CNN-A có 1 tầng với khoảng 7.500 tham số; CNN-B thêm 1 tầng lên khoảng 36.000 tham số; và CNN-C có 3 tầng, hơn 85.000 tham số. Tất cả đều chạy trên cùng 3 random seed `42, 123, 2026`, dùng Adam, batch 64 và dừng sớm theo `val_loss`. Riêng CNN-B đạt Macro-F1 validation cao nhất là 0,9535 nên được chọn làm mô hình đại diện trước khi mở tập test."*

### Slide 6 — Kết quả E1–E2: Sâu hơn có tốt hơn? *(6:20 – 7:50)*
- **Lời nói gợi ý:**
  > *"Và đây là kết quả khi chấm tập test. Nếu chỉ đoán mò theo lớp phổ biến nhất trong tập train là Nằm, ta chỉ được 18,22%. Trong khi đó CNN-B đạt trung bình 91,53% Accuracy và 0,9161 Macro-F1.*
  > *Nhưng có một chi tiết đáng chú ý: nhiều người hay nghĩ mạng sâu hơn, nhiều tham số hơn thì mặc định sẽ tốt hơn. Thực tế trên tập này lại không như vậy. CNN-C có số tham số gấp 2,4 lần CNN-B và chạy lâu gấp đôi (hơn 71 giây so với 35 giây), nhưng điểm trung bình lại chỉ đạt 91,26%. Khi chạy kiểm định McNemar và Wilcoxon sau đó, cả `p` đều từ 0,27 trở lên — tức là chênh lệch giữa 3 độ sâu chưa có ý nghĩa thống kê. Rốt cục, trên dữ liệu cỡ nhỏ, thêm lớp không phải lúc nào cũng là câu trả lời."*

### Slide 7 — Quá trình học & khoảng cách Validation–Test *(7:50 – 9:00)*
- **Lời nói gợi ý:**
  > *"Nhìn vào đường cong huấn luyện của CNN-B qua 3 seed, mọi người sẽ thấy loss trên tập train cứ giảm đều, nhưng loss trên validation lại sớm đi ngang rồi bật ngược lên. May nhờ có cơ chế lưu checkpoint tại điểm `val_loss` thấp nhất — ở epoch 2, 12 và 8 — nên mô hình tránh được việc học thuộc lòng 17 người train.*
  > *Dù vậy, vẫn có một khoảng hụt khá rõ: trên 4 người validation mô hình đạt 95,04%, sang 9 người test chỉ còn 91,53% — chênh 3,51 điểm phần trăm. Lúc này nhóm bắt đầu tự hỏi: 3,5% rơi đi đó thực ra đang rớt ở chỗ nào?"*

### Slide 8 — Điểm mù #1: Ba phần tư lỗi nằm ở Ngồi–Đứng *(9:00 – 10:15)*
- **Lời nói gợi ý:**
  > *"Mở ma trận nhầm lẫn của lượt định trước CNN-B seed 42 ra, câu trả lời hiện lên ngay lập tức. Với 4 hoạt động có chuyển động rõ và tư thế Nằm, mô hình làm rất tốt — Recall từ 93,8% đến gần 100%. Nhưng nhìn xuống hai dòng Ngồi và Đứng: có tới 104 cửa sổ Ngồi bị đoán thành Đứng và 93 cửa sổ Đứng bị đoán thành Ngồi. Riêng một cặp này đã chiếm 197 trên 265 lỗi — tức 74,3%, và ở hai seed kia còn lên tới 78,4%. Hóa ra con số hơn 91% tưởng rất đẹp kia lại đang che giấu một điểm mù lớn ở tư thế tĩnh."*

### Slide 9 — Điểm mù #2: Chênh lệch giữa các cá nhân *(10:15 – 11:25)*
- **Lời nói gợi ý:**
  > *"Chưa dừng ở đó, nhóm thử tách kết quả theo từng người trong 9 người test. Kết quả khá giật mình: người ID 24 gần như đúng tuyệt đối 99,91%, nhưng người ID 10 lại tụt xuống chỉ còn 71,88%. Rõ ràng một con số trung bình 91,5% không bảo đảm rằng ai đeo điện thoại lên cũng nhận được chất lượng như nhau.*
  > *Đến đây trong đầu nhóm nảy ra hai câu hỏi rất cụ thể: Thứ nhất, lỗi Ngồi–Đứng là do tầng phân loại cuối phân chia kém, hay ngay từ đặc trưng mà CNN học ra hai lớp này đã dính vào nhau rồi? Thứ hai, người ID 10 thấp như vậy là do dữ liệu của người này bị gán nhãn nhiễu, hay do cách biểu diễn của CNN không chịu nổi sự khác biệt cá nhân?"*

### Slide 10 — Soi vào bên trong CNN-B bằng t-SNE (E5) *(11:25 – 12:55)*
- **Lời nói gợi ý:**
  > *"Để không phải đoán mò, nhóm mở checkpoint CNN-B seed 42 đã khóa, rút thẳng vector đặc trưng 128 chiều ở tầng GlobalAveragePooling ra rồi chiếu xuống 2D bằng t-SNE.*
  > *Nhìn khung bên trái theo hoạt động, bức tranh rất rõ ràng: Đi bộ, Lên cầu thang, Xuống cầu thang và Nằm đứng tách thành 4 cụm cực kỳ sạch sẽ. Riêng Ngồi (màu hồng) và Đứng (màu vàng) ở góc dưới trái lại đan xen thẳng vào nhau. Điều này cho thấy bản thân các bộ lọc tích chập 1D đã chưa tách được hai tư thế tĩnh này.*
  > *Còn nhìn sang khung bên phải theo người dùng: các chấm xanh của ID 24 nằm gọn giữa tâm mọi cụm, trong khi các chấm đỏ của ID 10 lại bị trôi ra rìa và rơi đúng vào vùng giao giữa Ngồi và Đứng. Đây là bằng chứng trực quan của hiện tượng dịch chuyển phân bố giữa các cá nhân."*

### Slide 11 — Mô hình có biết khi nào mình đang đoán sai? (ECE) *(12:55 – 14:00)*
- **Lời nói gợi ý:**
  > *"Nhóm kiểm tra thêm một ý rất thực tế: nếu mô hình hay nhầm Ngồi–Đứng, liệu lúc nhầm nó có 'phân vân' kiểu xác suất 50–50 để mình lọc ra hay không? Đáng tiếc là không đơn giản như vậy. Tuy chỉ số hiệu chỉnh tổng thể ECE khá thấp (trung bình 0,0318), nhưng riêng ở các ca nhầm Ngồi–Đứng, độ tự tin trung bình của CNN-B vẫn lên tới 72–78%. Thậm chí có từ 29% đến gần 47% số lỗi Ngồi–Đứng bị mô hình đoán sai với độ tự tin từ 80% trở lên. Nói cách khác, nó tự tin sai — nên đặt ngưỡng xác suất đơn thuần sẽ không giải quyết được gốc rễ vấn đề."*

### Slide 12 — Bước ngoặt: Đặt cạnh 561 đặc trưng thủ công (E3 & E4a) *(14:00 – 15:35)*
- **Lời nói gợi ý:**
  > *"Lúc này nhóm quay lại câu hỏi khó chịu nhất mà từ đầu mình chưa trả lời: thắng baseline 18% thì dễ rồi, nhưng đặt CNN-B lên bàn cân sòng phẳng với 561 đặc trưng thủ công có sẵn của UCI HAR thì sao? Nhóm chạy Protocol 2.0 trên đúng cùng cách chia 17/4/9, chọn siêu tham số cho Random Forest và RBF-SVM hoàn toàn trên validation rồi mới chấm test.*
  > *Kết quả khá thú vị và đáng suy ngẫm: CNN-B (91,53%) gần như ngang ngửa Random Forest (92,03%, kiểm định không khác biệt thống kê). Nhưng RBF-SVM chỉ mất hơn 2 giây huấn luyện lại đạt tới 95,35% và Macro-F1 0,9528 — vượt CNN-B rõ rệt ở mức cửa sổ ($p = 2{,}6 \times 10^{-14}$). Tuy nhiên, khi xét ở mức 9 người dùng bằng Wilcoxon thì $p = 0{,}25$, vì thực tế trên 3 trên 9 người test (ID 12, 20, 24), CNN-B vẫn đạt ngang hoặc nhỉnh hơn SVM."*

### Slide 13 — Ai mạnh ở đâu? & Khảo sát 5 nhóm cảm biến *(15:35 – 17:05)*
- **Lời nói gợi ý:**
  > *"Nếu nhìn vào biểu đồ Recall từng lớp ở đây, mọi mảnh ghép lập tức khớp vào nhau. Ở các hoạt động có chuyển động tuần hoàn như Xuống cầu thang, 1D CNN học thẳng từ tín hiệu thô đạt Recall 98,33% — vượt cả RBF-SVM (91,90%) lẫn Random Forest (87,70%) mà không cần ai ngồi thiết kế đặc trưng. Ngược lại, ở tư thế tĩnh Ngồi–Đứng trên một tập dữ liệu khá nhỏ chỉ có 17 người train, 561 đặc trưng thủ công có sẵn góc giữa gia tốc và vector trọng lực nên giúp RBF-SVM cắt gần 60% lỗi Ngồi–Đứng (từ 192 xuống 78).*
  > *Và đây là câu trả lời dứt điểm cho nghi vấn về người ID 10: khi chuyển sang RBF-SVM, chính người ID 10 nhảy vọt từ 71,88% lên 90,14%. Điều đó chứng minh dữ liệu của ID 10 không hề bị gán nhãn sai — vấn đề nằm ở giới hạn biểu diễn của CNN gọn trên tập nhỏ.*
  > *Ngoài ra, trong phần khảo sát khám phá 5 nhóm cảm biến trên validation, đủ 9 kênh vẫn cho Macro-F1 cao nhất (0,9535). Một phản ví dụ khá hay là tổ hợp `body_acc + gyro` tuy ít lỗi Ngồi–Đứng hơn (35,3 so với 50,3), nhưng lại đẩy nhầm Ngồi sang Nằm rất nhiều — nhắc mình rằng không nên chỉ nhìn một cặp lỗi đơn lẻ mà bỏ qua toàn cục."*

### Slide 14 — Nhìn thẳng vào giới hạn (Threats to Validity) & Tổng kết H1–H4 *(17:05 – 19:00)*
- **Lời nói gợi ý:**
  > *"Trước khi kết thúc, nhóm muốn nhìn thẳng vào 4 giới hạn của chính bài làm này — phần mà trong nghiên cứu hay gọi là Threats to Validity. Về nội tại, nhóm đã kiểm soát rất chặt việc tách người và khóa SHA-256. Nhưng về cấu trúc, việc tăng tầng CNN làm đổi cả số tham số lẫn trường tiếp nhận, còn cửa sổ chồng lấn 50% làm các mẫu trong kiểm định McNemar không độc lập hoàn toàn. Về kết luận, tập test chỉ có 9 người nên độ mạnh của kiểm định Wilcoxon còn hạn chế. Và về ngoại tại, toàn bộ kết quả mới nằm trên một bộ dữ liệu đeo điện thoại ở eo, chưa thể suy rộng ra túi quần, đồng hồ thông minh hay đo pin thực tế.*
  > *Tóm gọn lại 4 giả thuyết: H1 và H2 được hỗ trợ rõ ràng; H3 cho thấy tăng độ sâu chưa tạo cải thiện có ý nghĩa thống kê; còn H4 mang lại cái nhìn công bằng nhất — 1D CNN thắng ở hoạt động động, trong khi đặc trưng thủ công 561 chiều + SVM vẫn chiếm ưu thế ở tư thế tĩnh khi dữ liệu huấn luyện còn nhỏ."*

### Slide 15 — Kết thúc & Sẵn sàng Q&A *(19:00 – 20:00)*
- **Lời nói gợi ý:**
  > *"Rốt cục, điều nhóm tâm đắc nhất sau dự án này không phải là con số 91,5% hay 95,3%, mà là kỷ luật giữ dữ liệu sạch, không giấu nhược điểm của mô hình mình chọn, và mọi bảng biểu từ báo cáo đến slide đều có thể kiểm chứng lại bằng mã nguồn và mã băm SHA-256. Cảm ơn quý Thầy Cô và các bạn đã lắng nghe. Nhóm rất mong nhận được các câu hỏi và góp ý ạ."*

---

## Bộ 4 câu Q&A phản biện (giọng điềm tĩnh, chắc chắn)

1. **Hỏi:** *“SVM đạt 95,35% cao hơn CNN-B 91,53%, vậy nhóm dùng CNN có ý nghĩa gì?”*
   - **Trả lời:** “Thật ra kết quả này lại là điều rất đúng bản chất thực tế. Trên tập dữ liệu nhỏ chỉ có 17 người fit-train, 561 đặc trưng thủ công đã được chuyên gia tính sẵn góc trọng lực nên tách tư thế tĩnh Ngồi–Đứng rất tốt. Nhưng điểm mạnh của 1D CNN nằm ở chỗ nó không cần bất kỳ bước trích đặc trưng thủ công nào mà vẫn vượt SVM ở các hoạt động động như xuống cầu thang (98,33% so với 91,90%). Nên thay vì chọn một bỏ một, hướng hợp lý tiếp theo là kết hợp cả hai — như tFFT+CNN hoặc đưa thêm thông tin góc trọng lực vào mạng.”

2. **Hỏi:** *“Vì sao McNemar cho $p = 2{,}6 \times 10^{-14}$ nhưng Wilcoxon theo người lại ra $p = 0{,}25$?”*
   - **Trả lời:** “Có hai lý do rất rõ. Thứ nhất, McNemar tính trên 2.947 cửa sổ chồng lấn 50%, các mẫu không độc lập hoàn toàn nên p-value dễ bị khuếch đại. Thứ hai, khi nhìn từng người trong 9 người test, SVM thắng rất đậm ở ID 10 (+18,3%) và ID 9 (+11,0%), nhưng trên 3 người khác là ID 12, 20 và 24 thì CNN-B lại cao hơn hoặc ngang SVM. Với cỡ mẫu chỉ 9 người, kiểm định Wilcoxon không đủ bằng chứng để nói SVM thắng đồng đều trên mọi cá nhân.”

3. **Hỏi:** *“Làm thêm Protocol 2.0 sau khi đã biết kết quả test của Protocol 1.0 thì có bị rò rỉ dữ liệu không?”*
   - **Trả lời:** “Nhóm tách rạch ròi hai phần để tránh chuyện đó. Protocol 1.0 đã khóa hoàn toàn trong `results/` và kiểm tra lại bằng `har_project verify` vẫn nguyên vẹn 100%. Còn ở Protocol 2.0, toàn bộ lưới siêu tham số của SVM và Random Forest chỉ được chấm và chọn trên 4 người validation cố định trước khi đánh giá test một lần, và nhóm cũng ghi minh bạch trong `protocol_v2.md` đây là giai đoạn đối chiếu bổ sung.”

4. **Hỏi:** *“Làm sao chắc người ID 10 bị dịch chuyển phân bố chứ không phải dữ liệu bị lỗi?”*
   - **Trả lời:** “Nhóm có hai bằng chứng ghép lại: trên t-SNE, các điểm của ID 10 vẫn gom thành cụm nhưng bị lệch ra rìa so với tâm cụm chung; và thuyết phục nhất là khi đưa đúng dữ liệu của người ID 10 sang RBF-SVM trên 561 đặc trưng, độ chính xác nhảy thẳng từ 71,88% lên 90,14%. Như vậy nhãn của ID 10 hoàn toàn nhất quán, chỉ là biểu diễn của CNN-B chưa đủ bất biến với đặc thù tín hiệu của người này.”
