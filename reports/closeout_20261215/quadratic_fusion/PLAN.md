# Logistic bậc hai có tương tác R18 × R50 · 15/12/2026

Phân tích thăm dò trên BUS-BRA đã được sử dụng nhiều lần. Mốc hiện tại 43 FN/59 FP, đúng 962/1.064. Không huấn luyện lại CNN.

- L0 gồm x = R18 và y = R50; L1 thêm xy; L2 gồm x,y,x²,y²,xy. L2 là phương án chính, L0 là đối chứng trực tiếp, L1 giúp tách phần tương tác với bình phương. Các điểm được gộp theo người.
- Hai nguồn tách biệt: điểm gốc và điểm sau toàn bộ tiền xử lý hiện tại. Với nguồn sau xử lý, báo thêm đối chứng giữ cờ bất đồng gốc.
- Chia 5 nhóm người phân tầng nhãn trong mỗi phần CNN gốc như các vòng gần đây. Học trên 4 nhóm và đánh giá nhóm thứ năm, mỗi người một dự đoán. Nhóm học và chấm dùng cùng bộ trọng số CNN theo hồ sơ chưa học trên người của phần kiểm tra gốc.
- Ridge chuẩn hóa biến trên phần học, không phạt hệ số chặn. Lưới cố định 0,0001/0,001/0,01/0,1/1. Vòng trong 4 phần chọn mức co theo log-loss (đối chứng theo nghiên cứu trước), và theo ít FN nhất khi FP không vượt floor((59/722) × số lành nhóm học) (chính). Nếu hòa, ít FP rồi log-loss thấp rồi co mạnh hơn.
- Với phương án chính, ngưỡng cũng chọn trên điểm giữ lại ở vòng trong. Cờ gốc được tính vào ràng buộc FP khi sử dụng. Báo phụ ngưỡng 0,5. Không dùng nhãn người được chấm để chọn mô hình hoặc ngưỡng.
- Đạt mục tiêu khi FN <43 và FP ≤59. Ghi ca mới đúng/sai. Kiểm tra thêm 20 cách chia cho mô hình tuyến tính và L2 trên điểm đã xử lý giữ cờ, lựa chọn theo độ nhạy là chính, để xem tính ổn định. Không chọn seed tốt nhất.
- Khoảng bootstrap theo người trên dự đoán giữ cố định và McNemar mang tính mô tả. Kiểm tra chéo mới không xóa lịch sử sử dụng dữ liệu khi xây dựng các quy tắc trước.
