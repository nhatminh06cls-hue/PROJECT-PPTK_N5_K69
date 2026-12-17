# Nhật ký prompt

Ghi prompt quan trọng và lý do dùng. Nếu không dùng AI, ghi dòng: "Không sử dụng công cụ AI tạo sinh."

| Ngày | Công cụ | Prompt | Mục đích | Đầu ra đã dùng | Cách kiểm chứng |
|---|---|---|---|---|---|
| Trước 2026-12-03 | ChatGPT/Codex | “okay nghiên cứu sâu hơn để trả lời câu hỏi đi nhé” | Đào sâu hướng trích xuất đặc trưng từ ảnh và đánh giá bằng thống kê. | Câu hỏi về giá trị bổ sung của một biến hình dạng trên nền đặc trưng mức xám. | So với tiền lệ trong nghiên cứu siêu âm vú và đối chiếu với phép đo thực sự được tính từ mask. |
| Trước 2026-12-03 | ChatGPT/Codex | “cậu tiếp tục thực hiện và triển khai để đưa ra một kết quả cuối” | Thử nghiệm và tổng hợp kết quả từ các bộ ảnh. | So sánh hai công thức ở độ nhạy mục tiêu, phép thử giữ ngưỡng BUS-BRA và phân tích giới hạn. | Đối chiếu số tổn thương ác phát hiện được, số tổn thương lành bị báo nhầm và KTC 95% với đầu ra phân tích. |
| 2026-12-03 | Codex (GPT-6) | “repo tôi cũng làm rồi, bạn cứ làm theo hướng dẫn thôi” | Điền hồ sơ M1 trong repo của nhóm. | Tên đề tài, biểu mẫu câu hỏi, khai báo AI, nhật ký prompt và ghi chú tiến độ. | Đối chiếu từng tệp với hướng dẫn M1, giữ nguyên ô M2 và chạy bộ kiểm tra của repo. |
| 2026-12-03 | Codex (GPT-6) | “làm nốt mấy phần này đi cả m234” | Hoàn thành quy trình M2–M4. | Hồ sơ mốc, mã tái lập và báo cáo. | Đọc hướng dẫn từng mốc, kiểm tra DOI, tái lập từ ZIP QAMEBI, chạy check và CI. |

## Cập nhật kết thúc nghiên cứu

| Ngày | Công cụ | Prompt | Mục đích | Đầu ra đã dùng | Cách kiểm chứng |
|---|---|---|---|---|---|
| 2026-12-15 | Codex | “thử logistic bậc hai có tương tác giữa điểm r18 và r50” | Đánh giá phép ghép phi tuyến với mốc 43 FN/59 FP | Bảng tổng hợp quadratic_fusion và mã nguồn | Đối chiếu người, điểm, nghiệm tối ưu và dự đoán giữ lại trong môi trường gốc |
| 2026-12-15 | Codex | “thôi dừng nghiên cứu tại đây… giúp tôi đẩy lên git” | Kết thúc nghiên cứu, lưu kết quả và mã vào repo | Bản tổng kết BUS-BRA, số tổng hợp, snapshot mã, kiểm tra và ghi chú giới hạn | Đối chiếu SHA-256, kiểm tra tổng hợp, chạy kiểm tra repo trước khi đẩy nhánh |

## Cập nhật slide và phần đóng góp

| Ngày | Công cụ | Prompt | Mục đích | Đầu ra đã dùng | Cách kiểm chứng |
|---|---|---|---|---|---|
| 2026-12-17 | ChatGPT/Codex | “như cũ là đẹp rồi nhưng bạn cần giải thích chi tiết hơn thôi” | Giữ bộ slide gọn, đưa phần giải thích sâu vào Notes | PowerPoint 21 slide và tài liệu giải thích từng trang | So sánh bản render 21 slide với bản cũ, không có trang thay đổi hình thức; kiểm tra toàn bộ Notes được lưu trong tệp |
| 2026-12-17 | ChatGPT/Codex | “đẩy slide này lên git… phần đóng góp… 47–53” và xác nhận các việc đọc tài liệu, kiểm tra kết quả, rà slide, chuẩn bị thuyết trình | Đưa bộ slide mới nhất vào repo và cập nhật bản kê đóng góp | reports/slides; TV1 53%, TV2 47%; khai báo AI | Phân công và tỷ lệ theo xác nhận của người phụ trách; kiểm tra các tệp, liên kết và bộ kiểm tra của repo trước khi mở PR |
