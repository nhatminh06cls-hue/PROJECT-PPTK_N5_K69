# Logistic hai điểm mạng và tỷ lệ cao/rộng · 15/12/2026

Phân tích thăm dò nội bộ. Dữ liệu, các lỗi và các quy tắc trước đã được xem. Không hứa xác nhận độc lập. Chốt trước kết quả hồi quy mới.

- Mốc hiện tại là 43 FN, 59 FP (962/1.064) của tăng sáng +3 và giảm tương phản 10% ở nhóm thấp và được giãn. Mốc 90,32% là 44/59. Báo cả hai.
- Chính dùng điểm R18 và R50 gốc, lấy trung bình theo người. M0 logistic hai điểm, M1 thêm tỷ lệ cao/rộng liên tục, trung bình theo người. Ridge chuẩn hóa biến theo phần học, không phạt hệ số chặn.
- Phụ dùng hai điểm mạng sau toàn bộ cách tiền xử lý hiện tại. Tính lại đúng kết luận hiện tại bằng cách gộp đều và cờ bất đồng gốc để kiểm tra. M0 và M1 vẫn là cùng câu hỏi, đổi nguồn điểm để xem khả năng bổ sung vào quy trình đang có.
- Mỗi phần CNN gốc có khoảng 212–214 người. Chia 5 nhóm người phân tầng nhãn trong chính phần đó. Học bộ ghép trên 4 nhóm, chấm nhóm còn lại. Điểm của cả nhóm học ghép và nhóm chấm đến từ cùng bộ trọng số CNN chưa được học trên người của phần gốc theo hồ sơ. Không gộp điểm từ bốn bộ CNN khác để học rồi chấm phần thứ năm.
- Trong nhóm học ghép, chia tiếp 4 phần để chọn mức ridge theo log-loss trung bình trong lưới 0,001 / 0,01 / 0,1 / 1. Ngưỡng chính chọn trên dự đoán giữ lại ở vòng trong, phát hiện nhiều ác nhất mà số FP không vượt hệ hiện tại trên nhóm học. Phụ dùng ngưỡng cố định 0,5. Giữ cách phá hòa theo mã cũ. Cờ bất đồng gốc là đối chứng bổ sung cho nguồn điểm đã xử lý.
- Tiêu chí đạt FN <43 và FP ≤59. So sánh riêng thay đổi do thêm H/W tại ngưỡng 0,5 và ngưỡng học. Ghi lỗi mới, McNemar và bootstrap theo người giữ dự đoán (không bao gồm bất định huấn luyện lại). 20 cách chia tiếp theo để mô tả độ nhạy, không chọn seed tốt nhất.

