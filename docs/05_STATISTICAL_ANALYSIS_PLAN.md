# 05. Kế hoạch phân tích thống kê (SAP)

> Ví dụ đã điền: [05_STATISTICAL_ANALYSIS_PLAN.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/05_STATISTICAL_ANALYSIS_PLAN.md)

| Mục đích | Định trước phân tích để tránh p-hacking |
|---|---|
| Chuẩn đầu ra | CLO3, CLO4, CLO5 |
| Hạn | M2 (tuần 8), **trước** phân tích chính thức; thay đổi ghi ở M3 |

Thay mỗi `[ĐIỀN ...]` bằng nội dung. Mục không áp dụng ghi `Không áp dụng — <lý do>`.

> Hồ sơ M2 được tổng hợp hồi cứu ngày 03/12/2026. Không có đăng ký trước cho toàn bộ chuỗi phân tích. Quy trình kiểm tra QAMEBI đã được lưu trước khi trích đặc trưng và chấm điểm bộ đó.

## Biến và phương pháp

**Biến kết cục** (tên cột, kiểu, đơn vị)

Nhãn nhị phân lành (0) hoặc ác (1). Kết cục chính là chênh lệch độ đặc hiệu theo cặp ở độ nhạy ≥90%, đơn vị điểm phần trăm. Kết cục phụ gồm ΔAUC và thay đổi độ nhạy, độ đặc hiệu khi khóa ngưỡng BUS-BRA.

**Biến giải thích và gây nhiễu** (lý do chọn)

Chuẩn hóa 5–95% từ histogram của hộp quanh mask nới 20 pixel, rồi tính trung vị, IQR và tỷ lệ pixel 0 trong mask. Nhánh bổ sung dùng 1 − solidity từ mask gốc. Nguồn, máy, chất lượng mask và phổ bệnh có thể làm thay đổi khả năng chuyển bộ. Không diễn giải các hệ số theo quan hệ nhân quả.

**Phương pháp chính** (kiểm định hoặc mô hình, cỡ hiệu ứng, khoảng tin cậy)

Chuẩn hóa biến theo trung bình và SD của 681 ca BUS-BRA. Khớp hai hồi quy logistic phạt L2 (hệ số phạt 1, không phạt hệ số chặn), cố định hệ số và ngưỡng phát triển. Trên từng tập đánh giá, chọn ngưỡng ROC cao nhất của mỗi nhánh vẫn phát hiện ≥90% ca ác. Ước lượng ΔSp từ cùng các ảnh. KTC phân vị hai phía 95% từ 5.000 bootstrap ghép cặp phân tầng theo nhãn, tính lại điểm ROC trên mỗi mẫu.

**Giả định và cách kiểm tra** (độc lập, phân phối, phương sai, tỷ lệ nguy cơ)

Hai nhánh phải có đúng cặp ảnh và nhãn giống nhau. BUS-BRA lấy một ảnh mỗi bệnh nhân và kiểm tra phân vùng không giao nhau. BrEaST dùng một ảnh mỗi bệnh nhân. QAMEBI coi ca ảnh là đơn vị độc lập với giới hạn thiếu mã bệnh nhân. KTC điều kiện trên các hệ số đã khóa.

## Cỡ mẫu và dự phòng

**Cỡ mẫu và lực kiểm định** (alpha, lực, cỡ hiệu ứng và nguồn; hoặc độ rộng khoảng tin cậy mục tiêu)

Dùng toàn bộ mẫu đủ điều kiện ở các bộ công khai. Báo cỡ mẫu lành và ác, KTC và độ rộng KTC để đánh giá độ chính xác. Không tính lại lực kiểm định từ hiệu ứng quan sát.

**Phân tích thay thế và độ nhạy** (phương án khi vi phạm giả định)

Áp dụng nguyên hai ngưỡng BUS-BRA trên các bộ khác và báo số dương tính giả, âm tính giả cùng ΔSe. Báo kết quả mỗi nguồn. Với dữ liệu có mã bệnh nhân và nhiều ảnh, bootstrap theo cụm bệnh nhân phù hợp hơn.

**Đa so sánh** (cách kiểm soát)

ΔSp trên QAMEBI là kết cục trọng tâm của phép thử đã khóa. Các bộ khác và chỉ số phụ là phân tích bổ trợ. KTC báo riêng cho từng so sánh, không hiệu chỉnh đồng thời.

## Thay đổi so với kế hoạch

**Thay đổi và lý do** (ngày, nội dung, lý do; không sửa đè kế hoạch cũ)

Trình tự thực tế: thí nghiệm vùng cắt và độ ổn định; chọn phép đo hình dạng và thử trên BrEaST; kiểm tra hai phân vùng BUS-BRA; khóa hai hệ số và phương án trước khi tính kết quả QAMEBI. Vì các bộ BUS-BRA và BrEaST đã được xem trước, kết quả của chúng được ghi là thăm dò. Số ca phát hiện bằng nhau có thể che các trường hợp đổi trạng thái, do đó báo số ca bỏ sót ở ngưỡng khóa riêng.

## Tiêu chí đạt

- Phương pháp khớp thiết kế và kiểu dữ liệu.
- Thay đổi sau M2 được ghi riêng.

## Lỗi thường gặp

- Chọn kiểm định sau khi xem p-value.
- Tính lực kiểm định hậu nghiệm từ chính kết quả.
