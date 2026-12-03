# 06. Đánh giá kết quả và mô hình

> Ví dụ đã điền: [06_MODEL_EVALUATION_TEMPLATE.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/06_MODEL_EVALUATION_TEMPLATE.md)

| Mục đích | Đánh giá hiệu năng, bất định và rủi ro lâm sàng. Phạm vi: đồng thuận phép đo, xét nghiệm chẩn đoán, hồi quy tuyến tính, logistic, sống còn; **không gồm học máy** |
|---|---|
| Chuẩn đầu ra | CLO4, CLO5 |
| Hạn | Nháp M3 (tuần 12); hoàn thiện M4 |

Thay mỗi `[ĐIỀN ...]` bằng nội dung. Mục không áp dụng ghi `Không áp dụng — <lý do>`.

## Hiệu năng

**Chỉ số phù hợp** (ví dụ độ chệch và giới hạn đồng thuận; Se, Sp, PPV, NPV, AUC; RMSE, R²; tỷ số nguy cơ)

Trên QAMEBI, ở độ nhạy 111/123 (90,2%), độ đặc hiệu tăng từ 23/109 (21,1%) lên 56/109 (51,4%). AUC tăng từ 0,574 lên 0,809. Với ngưỡng khóa, TP giảm từ 115 còn 110 trong khi FP giảm từ 97 còn 53. [Bảng số liệu](../data/processed/shape_evaluation.csv).

**Bất định** (khoảng tin cậy 95% cho mỗi chỉ số, cách tính)

ΔSp trên QAMEBI +30,3 điểm phần trăm (KTC 95% +10,1 đến +45,9). ΔAUC +0,235 (KTC 95% +0,166 đến +0,305). Khi giữ ngưỡng, ΔSe −4,1 điểm phần trăm (KTC 95% −9,8 đến +0,8). Bootstrap ghép cặp phân tầng, 5.000 lần. Báo độ nhạy/đặc hiệu từng nhánh dưới dạng số đếm và tập trung khoảng tin cậy vào chênh lệch ghép cặp.

**Chẩn đoán giả định** (đồ thị, kiểm tra và kết luận)

Kiểm tra độc lập đã xác nhận khớp số ca, AUC, phân vùng BUS-BRA và trùng pixel chính xác. Đồ thị so chênh lệch cho thấy độ lớn hiệu ứng thay đổi giữa các bộ. QAMEBI thiếu mã bệnh nhân để kiểm tra cụm. Các mẫu bootstrap cố định mô hình và dùng đơn vị bệnh nhân hoặc ảnh theo bộ.

## Rủi ro

**Hiệu chuẩn** (với mô hình dự báo xác suất; nếu không có, ghi Không áp dụng và lý do)

[ĐIỀN M4: hiệu chuẩn]

**Hệ quả của sai lầm** (âm tính giả, dương tính giả hoặc sai số đo trong bối cảnh lâm sàng)

[ĐIỀN M4: hệ quả của sai lầm]

**Giới hạn** (phạm vi không được suy rộng)

[ĐIỀN M4: giới hạn]

## Tiêu chí đạt

- Mọi chỉ số chính có khoảng tin cậy hoặc nêu lý do không có.

## Lỗi thường gặp

- Chỉ báo p-value.
- Đánh giá mô hình trên chính dữ liệu khớp mà không nói rõ.
