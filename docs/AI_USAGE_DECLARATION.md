# Khai báo sử dụng AI

> Ví dụ đã điền: [AI_USAGE_DECLARATION.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/AI_USAGE_DECLARATION.md)

Nếu không dùng, thay toàn bộ bảng bằng câu: "Không sử dụng công cụ AI tạo sinh khi thực hiện bài nộp này."

| Công cụ và phiên bản | Ngày | Mục đích | Phần bị ảnh hưởng | Cách kiểm chứng | Sai sót đã phát hiện |
|---|---|---|---|---|---|
| ChatGPT/Codex (phiên bản các phiên trước chưa xác định) | Trước 2026-12-03 | Tra cứu nguồn, hỗ trợ viết mã và phân tích thí nghiệm về tiền xử lý mức xám, đặc trưng hình dạng và độ đặc hiệu. | Thiết kế thí nghiệm và báo cáo thống kê dùng làm căn cứ cho M1. | Đối chiếu mô tả với bài báo gốc. Kiểm đếm nhãn và dự đoán theo bộ dữ liệu, kiểm tra lại phép tính độ nhạy, độ đặc hiệu và khoảng tin cậy bằng đầu ra phân tích. | Gợi ý ban đầu nhắc ảnh CT, đã sửa thành ảnh siêu âm vú. Tách so sánh ở độ nhạy mục tiêu với phép thử giữ nguyên ngưỡng từ BUS-BRA. |
| Codex (GPT-6) | 2026-12-03 | Tổng hợp câu hỏi nghiên cứu và điền hồ sơ M1 theo mẫu. | Tên đề tài, phần M1 trong biểu mẫu 01, hai bảng khai báo AI và ghi chú tiến độ. | Đối chiếu số liệu với báo cáo phân tích đã lưu, kiểm tra các ô M1 theo mẫu rồi chạy `python run.py check M1`. | Mẫu đề xuất so sánh ở độ nhạy mục tiêu. Ghi rõ ngưỡng trong phép so sánh này được xác định từ ROC của tập đánh giá. |

| Codex (GPT-6) | 2026-12-03 | Soạn hồ sơ M2–M4, lập pipeline tổng hợp và tái lập phép thử QAMEBI. | Y văn, kế hoạch phân tích, báo cáo, bảng tổng hợp, mã và notebook. | Đối chiếu trích dẫn theo nguồn, kiểm toán số đếm, chạy lại từ ZIP nguồn và kiểm tra bằng CI. | Làm rõ bước kéo giãn theo histogram và phạt L2 trong công thức. Bổ sung giới hạn do hồ sơ SAP viết hồi cứu và khác biệt ngưỡng. |

Chúng tôi chịu trách nhiệm hoàn toàn về bài nộp. Không đưa dữ liệu nhận diện được hoặc dữ liệu hạn chế truy cập vào công cụ AI.
