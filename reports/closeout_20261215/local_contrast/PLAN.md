# Tương phản cục bộ · BUS-BRA · 15/12/2026

Kế hoạch trước khi chạy. Đây là phân tích thăm dò nội bộ vì dữ liệu và nhiều phương án trước đã được xem.

- Đối chứng là cách cộng 3 mức xám sau khi chốt lựa chọn giãn R50 và cờ bất đồng trên ảnh gốc. Dùng lại 5 phần và 20 bộ trọng số, đánh giá một lần mỗi người. Đạt mục tiêu nếu FN < 44 và FP ≤ 59. Ghi riêng lỗi mới.
- Trên ảnh 224 × 224 đã cộng 3, đo độ chênh có dấu giữa trung vị trong đường khoanh gốc và trung vị vành ngoài cách 3–8 pixel (khoảng cách bàn cờ, loại vùng đệm). Cộng vào vùng trong một phần độ chênh có dấu, giảm dần tác động ở 3 lớp pixel sát mép. Không tác động bên ngoài. Giữ nguyên vị trí và hai mặt nạ.
- Phép chính là tăng 5% độ chênh mục tiêu trên tất cả ảnh. Thử độ nhạy ở +2,5%, +10%, đối chứng giảm 2,5%, 5%, 10%. Ghi độ chênh thực đạt vì có làm tròn, giới hạn 0–255 và giảm dần ở mép.
- Phân tích phụ: chỉ tăng ở người có độ chênh tuyệt đối thấp hơn hoặc bằng trung vị 4 phần còn lại. Kiểm tra cả phương án đưa gần trung vị bằng tăng ở nửa thấp và giảm ở nửa cao cùng cường độ. Chọn theo ảnh trước khi đối chiếu nhãn. Không chọn mức riêng cho từng người theo kết quả.
- Đối chiếu kết luận theo cặp, McNemar chính xác hai phía, đếm chuyển đúng/sai theo lớp và theo từng phần. Đánh giá độ ổn định theo mức tác động. Không huấn luyện hay thay đổi ngưỡng phân loại.
