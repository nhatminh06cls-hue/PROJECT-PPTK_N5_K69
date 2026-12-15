# LDA trên đặc trưng R18 và R50 · 15/12/2026
Phân tích thăm dò nội bộ, cùng người đã được dùng khảo sát trước đây. Chốt trước khi tính đặc trưng và kết quả mới.

- Lấy đầu ra global average pooling trước fully connected, ba R18 (mỗi mạng 512 chiều) và một R50 (2.048 chiều). Nối ba R18 thành 1.536 chiều vì các mạng có tọa độ đặc trưng khác nhau. Nối với R50 thành 3.584 chiều.
- Hai nguồn đầu vào tách biệt: (1) ảnh ba kênh gốc, (2) ảnh đang dùng để đạt 43 FN/59 FP, gồm +3 xám, đường khoanh R50 giãn có chọn lọc và giảm tương phản 10% ở nhóm thấp và đã giãn. Không học lại CNN. Đối chiếu điểm phân loại được tính từ các đặc trưng với toàn bộ điểm lưu để xác nhận trích xuất.
- Gộp đặc trưng từng mạng theo người, giữ toàn bộ ảnh cùng người cùng nhóm. Chỉ học bộ LDA trong từng phần kiểm tra CNN gốc để nhóm tham chiếu và nhóm được chấm dùng cùng tọa độ đặc trưng và bộ trọng số chưa học trên họ theo hồ sơ.
- Chia 5 nhóm người phân tầng nhãn trong mỗi phần CNN gốc. Trong 4 nhóm học, dùng thêm 4 phần để chọn độ co covariance 0,1 / 0,5 / 0,9 theo log-loss. Chuẩn hóa và covariance chỉ ước lượng từ phần học. LDA giả định covariance chung cho hai lớp, được co về ma trận đơn vị nhân phương sai trung bình.
- Chính so tổng hợp hai nhánh. Phụ so R18 riêng và R50 riêng để xem kết hợp có ích không. Thử mốc điểm 0,5 và ngưỡng học từ dự đoán giữ lại vòng trong, giới hạn FP bằng hệ hiện tại trong nhóm học. Với điểm đã xử lý, thêm đối chứng giữ cờ bất đồng gốc.
- Đạt mục tiêu khi FN <43 và FP ≤59 trên toàn 1.064 người, đồng thời ghi cả ca mới sai và mới đúng. Đánh giá lại 20 cách chia cùng người. Không chọn seed tốt nhất.
- Báo chỉ số phân loại, AUC/Brier/log-loss, so sánh McNemar và bootstrap theo người với dự đoán cố định. Việc đánh giá nội bộ này không xóa lịch sử dùng nhãn để xây dựng các quy tắc trước.

## Bổ sung khi kiểm tra ước lượng
Mọi bộ ghép đầy đủ ở vòng đầu chọn độ co 0,9, đúng biên trên lưới. Trước khi đánh giá lưới rộng hơn, bổ sung 0,99 và 1 để kiểm tra ranh giới này. Dùng điểm phân biệt tuyến tính trực tiếp để học ngưỡng và tính AUC, tránh các điểm xác suất rất gần 1 bị làm tròn thành cùng giá trị. Ngưỡng điểm phân biệt 0 tương đương xác suất 0,5. Nhãn kiểm tra vẫn không tham gia chọn độ co hay ngưỡng. Lặp 20 cách chia cho nhánh kết hợp hai mạng là phương án chính. Các nhánh riêng là đối chứng phụ ở lượt đầu.
