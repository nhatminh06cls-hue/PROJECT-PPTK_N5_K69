# Báo cáo cuối của hướng hình dạng và hồi quy mức xám

Hồ sơ này được giữ theo lịch sử M4. Xem [tổng kết nghiên cứu R18 + R50 ngày 15/12/2026](closeout_20261215/README.md) cho giai đoạn nghiên cứu bổ sung và quyết định dừng thử nghiệm.

Tối đa 3.000 từ, không tính phụ lục.

## Tóm tắt
Nhóm đánh giá giá trị gia tăng của một biến hình dạng từ mask trong phân loại tổn thương vú trên siêu âm. Hai hồi quy logistic phát triển trên 681 ca BUS-BRA được giữ nguyên khi kiểm tra. Trên QAMEBI (232 ảnh tổn thương), thêm hình dạng nâng độ đặc hiệu từ 21,1% lên 51,4% ở độ nhạy 90,2%, chênh lệch +30,3 điểm phần trăm (KTC 95% +10,1 đến +45,9). Trên BrEaST, KTC còn chứa 0. Áp ngưỡng cố định BUS-BRA lên QAMEBI làm giảm báo nhầm nhưng tăng bỏ sót. Hiệu quả ở vùng độ nhạy cao phụ thuộc vào bộ và cách đặt ngưỡng.

## Đặt vấn đề
Từ ảnh siêu âm đã khoanh tổn thương, có thể định lượng mức xám và hình dạng để hỗ trợ phân tích lành–ác. Mức xám thay đổi theo vùng dùng để chuẩn hóa histogram. Đặc trưng hình dạng kết xuất từ mask có thể bổ sung thông tin độc lập về hình học. Nhóm hỏi liệu thêm phần diện tích bao lồi nằm ngoài mask có tăng độ đặc hiệu ở vùng độ nhạy tối thiểu 90% trên bộ ảnh khác, khi giữ nguyên mô hình thống kê và đối chứng mức xám.

## Phương pháp
Phân tích hồi cứu sử dụng BUS-BRA, BrEaST và QAMEBI. BUS-BRA chọn một ảnh trên mỗi bệnh nhân, lấy 681 ca (462 lành, 219 ác) để ước lượng, 212 ca kiểm tra và 171 ca validation. BrEaST có 252 ca đủ điều kiện. QAMEBI có 232 cặp ảnh/mask (109 lành, 123 ác). Dùng nhãn tham chiếu của bộ dữ liệu.

Nhánh đối chứng dùng trung vị mức xám, khoảng tứ phân vị và tỷ lệ pixel bằng 0 trong mask sau kéo giãn 5–95% theo histogram hộp bao nới 20 pixel. Nhánh kết hợp thêm `1 − solidity` từ mask gốc. Hai nhánh dùng hồi quy logistic L2 với chuẩn hóa biến từ tập phát triển. Hệ số và ngưỡng phát triển cố định.

So độ đặc hiệu tại ngưỡng ROC cao nhất vẫn phát hiện ít nhất 90% số ca ác. Bootstrap ghép cặp 5.000 lần, phân tầng theo lớp và tính lại ngưỡng trong mỗi vòng. Báo riêng hiệu năng khi áp hai ngưỡng khóa từ BUS-BRA. Phân tích mức xám và các bộ đã dùng trước có tính thăm dò. Phương án kiểm tra QAMEBI được lưu trước khi trích đặc trưng của bộ đó. [SAP và lịch sử](../docs/05_STATISTICAL_ANALYSIS_PLAN.md).

## Kết quả
| Tập đánh giá | Đơn vị và cỡ mẫu | Δ độ đặc hiệu ở độ nhạy ≥90%, điểm % [KTC 95%] |
|---|---|---|
| BUS-BRA kiểm tra | 212 bệnh nhân | +35,4 [9,7 đến 50,7] |
| BUS-BRA validation | 171 bệnh nhân | +6,0 [−12,9 đến 36,2] |
| BrEaST | 252 bệnh nhân | +6,5 [−9,7 đến 28,6] |
| QAMEBI | 232 ảnh tổn thương | +30,3 [10,1 đến 45,9] |

Ở điểm ROC tương ứng trên QAMEBI, cả hai nhánh phát hiện 111/123 tổn thương ác. Số báo nhầm giảm 86 còn 53 trên 109 tổn thương lành. Sáu ca ác chuyển từ bỏ sót sang phát hiện, sáu ca ác khác đổi theo chiều ngược lại. AUC tăng 0,574 lên 0,809 (Δ +0,235, KTC 95% +0,166 đến +0,305).

Khi giữ ngưỡng BUS-BRA, báo nhầm giảm 97 còn 53 và bỏ sót tăng 8 lên 13. Δ độ nhạy −4,1 điểm phần trăm (KTC 95% −9,8 đến +0,8). Brier trên QAMEBI giảm 0,272 xuống 0,191 trong phép kiểm tra mô tả. Hai mô hình có xác suất trung bình thấp hơn tỷ lệ ác quan sát của mẫu (53,0%).

Trong thí nghiệm tiền xử lý riêng trên BrEaST, cố định tỷ trọng histogram 48,4% trong và 51,6% ngoài mask làm giảm biến động tuyệt đối khi đổi viền 10 thành 20 pixel từ 4,16 còn 2,56 mức xám (mức giảm 1,60, KTC 95% 1,26 đến 1,93). Đây là kết quả về độ ổn định phép đo. Phép so sánh hai hồi quy không kết hợp thay đổi histogram này.

## Bàn luận
Biến hình dạng mang lại lợi ích gia tăng trên QAMEBI trong so sánh xếp hạng ở vùng độ nhạy cao. Kết quả BrEaST và validation BUS-BRA còn bất định. Khác biệt giữa các nguồn có thể bắt nguồn từ bệnh nhân được chọn, kỹ thuật thu và mask. QAMEBI dùng ảnh tổn thương làm đơn vị và thiếu mã bệnh nhân để đánh giá phụ thuộc. KTC bootstrap điều kiện trên hai công thức cố định. Các kết quả dựa trên ảnh đã có tổn thương và mask sẵn, chưa đánh giá sàng lọc, lợi ích lâm sàng hay triển khai. Repo giữ ảnh và dữ liệu cấp ca ngoài Git. [Đánh giá đạo đức](../docs/07_ETHICAL_REVIEW_TEMPLATE.md).

## Tài liệu tham khảo
- Gómez-Flores và cs. *BUS-BRA*. Medical Physics, 2024. [10.1002/mp.16812](https://doi.org/10.1002/mp.16812).
- Pawłowska và cs. *Curated benchmark dataset for ultrasound based breast lesion analysis*. Scientific Data, 2024. [10.1038/s41597-024-02984-z](https://doi.org/10.1038/s41597-024-02984-z).
- Abbasian Ardakani và cs. *An open-access breast lesion ultrasound image database*. Computers in Biology and Medicine, 2023. [10.1016/j.compbiomed.2022.106438](https://doi.org/10.1016/j.compbiomed.2022.106438).
- Huang và cs. *Computer-aided diagnosis using morphological features for classifying breast lesions on ultrasound*. Ultrasound in Obstetrics & Gynecology, 2008. [10.1002/uog.5205](https://doi.org/10.1002/uog.5205).
- Duron và cs. *Can we use radiomics in ultrasound imaging? Impact of preprocessing on feature repeatability*. Diagnostic and Interventional Imaging, 2021. [10.1016/j.diii.2021.10.004](https://doi.org/10.1016/j.diii.2021.10.004).
