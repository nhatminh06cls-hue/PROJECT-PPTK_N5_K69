# Khai báo sử dụng AI

> Ví dụ đã điền: [AI_USAGE_DECLARATION.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/AI_USAGE_DECLARATION.md)

Nếu không dùng, thay toàn bộ bảng bằng câu: "Không sử dụng công cụ AI tạo sinh khi thực hiện bài nộp này."

| Công cụ và phiên bản | Ngày | Mục đích | Phần bị ảnh hưởng | Cách kiểm chứng | Sai sót đã phát hiện |
|---|---|---|---|---|---|
| ChatGPT/Codex (phiên bản các phiên trước chưa xác định) | Trước 2026-12-03 | Tra cứu nguồn, hỗ trợ viết mã và phân tích thí nghiệm về tiền xử lý mức xám, đặc trưng hình dạng và độ đặc hiệu. | Thiết kế thí nghiệm và báo cáo thống kê dùng làm căn cứ cho M1. | Đối chiếu mô tả với bài báo gốc. Kiểm đếm nhãn và dự đoán theo bộ dữ liệu, kiểm tra lại phép tính độ nhạy, độ đặc hiệu và khoảng tin cậy bằng đầu ra phân tích. | Gợi ý ban đầu nhắc ảnh CT, đã sửa thành ảnh siêu âm vú. Tách so sánh ở độ nhạy mục tiêu với phép thử giữ nguyên ngưỡng từ BUS-BRA. |
| Codex (GPT-6) | 2026-12-03 | Tổng hợp câu hỏi nghiên cứu và điền hồ sơ M1 theo mẫu. | Tên đề tài, phần M1 trong biểu mẫu 01, hai bảng khai báo AI và ghi chú tiến độ. | Đối chiếu số liệu với báo cáo phân tích đã lưu, kiểm tra các ô M1 theo mẫu rồi chạy `python run.py check M1`. | Mẫu đề xuất so sánh ở độ nhạy mục tiêu. Ghi rõ ngưỡng trong phép so sánh này được xác định từ ROC của tập đánh giá. |

| Codex (GPT-6) | 2026-12-03 | Soạn hồ sơ M2–M4, lập pipeline tổng hợp và tái lập phép thử QAMEBI. | Y văn, kế hoạch phân tích, báo cáo, bảng tổng hợp, mã và notebook. | Đối chiếu trích dẫn theo nguồn, kiểm toán số đếm, chạy lại từ ZIP nguồn và kiểm tra bằng CI. | Làm rõ bước kéo giãn theo histogram và phạt L2 trong công thức. Bổ sung giới hạn do hồ sơ SAP viết hồi cứu và khác biệt ngưỡng. |

Chúng tôi chịu trách nhiệm hoàn toàn về bài nộp. Không đưa dữ liệu nhận diện được hoặc dữ liệu hạn chế truy cập vào công cụ AI.

## Cập nhật giai đoạn kết thúc 15/12/2026

| Công cụ | Ngày | Mục đích | Phần bị ảnh hưởng | Cách kiểm chứng | Giới hạn đã ghi nhận |
|---|---|---|---|---|---|
| Codex (GPT-6.1 cho phiên kết thúc, các phiên trước theo nhật ký cũ) | 2026-12-15 | Hỗ trợ mã ghép điểm, thống kê và tổng kết theo yêu cầu người phụ trách | reports/closeout_20261215 và scripts/check_busbra_closeout.py | Đối chiếu các bảng gốc, kiểm tra nghiệm hồi quy/LDA và phép chọn trọng số trong môi trường nghiên cứu, kiểm tra SHA-256 và đếm lại tỷ lệ từ số tổng hợp | Các quy tắc được khảo sát nhiều lần trên cùng mẫu. Snapshot mã chưa kèm đủ dữ liệu và môi trường để tái lập toàn bộ. Chưa có review độc lập mới. |

## Cập nhật tài liệu báo cáo 17/12/2026

| Công cụ | Ngày | Mục đích | Phần bị ảnh hưởng | Cách kiểm chứng | Giới hạn đã ghi nhận |
|---|---|---|---|---|---|
| ChatGPT/Codex | 2026-12-17 | Bổ sung giải thích điểm mô hình, phép đo ở đường biên, trung vị, kiểm định theo cặp, căn cứ ngưỡng và trọng số; đưa tài liệu lên repo; soạn lại bảng đóng góp theo xác nhận của người phụ trách | reports/slides, docs/CONTRIBUTIONS.md, prompts/PROMPT_LOG.md | Kiểm tra số liệu với các đầu ra phân tích đã lưu; kiểm tra 21 slide không đổi hình thức trình chiếu sau xuất lại; kiểm tra Notes và cấu trúc tệp PowerPoint; tỷ lệ 53%/47% theo thông tin người phụ trách cung cấp | Chưa kiểm tra trực tiếp bằng PowerPoint; các kết quả và quy tắc vẫn có tính thăm dò, chưa xác nhận trên người mới. Bảng đóng góp là tự khai của nhóm, không đo từ số commit. |
