# Học trọng số ghép để tăng độ nhạy dưới giới hạn báo nhầm · 15/12/2026

Phân tích thăm dò nội bộ trên cùng BUS-BRA. Dữ liệu và nhiều quy tắc trước đã được xem. Không thay trọng số CNN, không thay ảnh.

- Mốc hiện tại 43 FN, 59 FP trên 342 ác/722 lành. Tỷ lệ 59/722 = 8,171745% thường viết 8,17% sau làm tròn. Dùng phân số 59/722 để giữ đúng mốc; ghi thêm tiêu chí 8,17% tuyệt đối tương ứng tối đa 58 FP trong mẫu cuối.
- Học trực tiếp s = w p18 + (1−w) p50, w trong lưới cố định 0 đến 1 bước 0,001. Với mỗi w, chọn ngưỡng nhỏ nhất có FP không vượt floor((59/722) × số lành nhóm học). Sau đó chọn w giúp TP lớn nhất, nếu hòa thì ít FP nhất, w gần 0,5 nhất, ngưỡng gần 0,5 nhất, rồi w nhỏ hơn. Tất cả bước chọn chỉ dùng nhóm học.
- Ba nguồn/cấu hình: điểm gốc, điểm sau tiền xử lý hiện tại, điểm sau xử lý giữ thêm cờ bất đồng gốc. Cờ chỉ chuyển kết luận sang ác và được tính vào FP khi ràng buộc. Chính là điểm sau xử lý giữ cờ, các cấu hình khác là đối chứng.
- Đối chứng học ngưỡng với w cố định 0,5 cùng mục tiêu FP, và w=0,5 ngưỡng 0,5. Phân biệt lợi ích do học trọng số với thay ngưỡng.
- Dùng lại 5 phần CNN gốc. Trong mỗi phần, chia 5 nhóm người phân tầng nhãn. Học trọng số và ngưỡng trên 4 nhóm, chấm nhóm còn lại. Người chấm và người học dùng cùng bộ trọng số CNN chưa học trên họ theo hồ sơ. Gộp đúng một dự đoán mỗi người. Không gộp các nguồn CNN khác phần để học chung.
- 20 cách chia bổ sung để kiểm tra độ nhạy. Không chọn seed tốt nhất. So ca mới đúng và sai, McNemar, khoảng bootstrap 5.000 lần theo người và phần/nhãn với dự đoán giữ cố định.
- Đây là tối ưu độ nhạy dưới ràng buộc FP thực nghiệm khi học, không phải thuật toán có bảo đảm Neyman–Pearson trên quần thể mới. Giới hạn có thể bị vượt trên người được giữ lại. Không tuyên bố kiểm soát chắc chắn tỷ lệ FP trên mẫu mới.

