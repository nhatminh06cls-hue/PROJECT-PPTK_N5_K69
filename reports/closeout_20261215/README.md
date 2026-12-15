# Tổng kết và dừng nghiên cứu BUS-BRA

Nhóm dừng mở rộng thí nghiệm ngày 15/12/2026 theo quyết định của người phụ trách dự án. Thư mục này bổ sung hồ sơ cho giai đoạn R18 + R50 và các phép thử đã thực hiện đến thời điểm dừng.

## Câu hỏi và phạm vi

Tổn thương đã có đường khoanh và nhãn lành/ác trong BUS-BRA. Hệ thống nhận ba kênh ảnh và ghép điểm ba R18 của nhóm với R50 của tác giả. Đơn vị đánh giá chính là người, gồm 1.064 người, 342 ác và 722 lành, tổng 1.875 ảnh. Hai ảnh cùng người được gộp điểm. Năm phần CNN gốc giữ người cùng ảnh trong một phần.

Câu hỏi của môn PPTK là mức thay đổi đường khoanh và các can thiệp đầu vào ảnh hưởng ra sao đến độ ổn định, bỏ sót ác tính và báo nhầm lành tính. Giãn và xử lý bất đồng là hai bước khác nhau. Bước bất đồng thay kết luận sau khi tính điểm.

## Các mốc quan sát trên BUS-BRA

| Giai đoạn | FN /342 | FP /722 | Accuracy |
|---|---:|---:|---:|
| Trung bình R18 + R50 | 50 | 62 | 89,47% |
| Giãn tất cả | 49 | 70 | 88,82% |
| Giãn chọn lọc | 47 | 61 | 89,85% |
| Thêm xử lý bất đồng | 45 | 61 | 90,04% |
| Thêm tăng sáng 3 mức | 44 | 59 | 90,32% |
| Thêm giảm tương phản có chọn lọc | 43 | 59 | 90,41% |

Xem [milestones.csv](milestones.csv). Kết quả 88,37% ở các hồ sơ trước tính trên 1.875 ảnh. Các tỷ lệ trong bảng này tính trên 1.064 người, không dùng chênh lệch giữa hai đơn vị để khẳng định cải thiện.

Bản trình bày HUST 21 slide tập trung vào đường khoanh và xử lý bất đồng, tương ứng mốc 90,04%. Mức 90,41% là quy tắc chọn sau khi xem lỗi, không được xem là hiệu quả đã xác nhận ở người mới.

## Những phép ghép thống kê cuối cùng

| Phép thử và cấu hình được nêu | FN | FP | Đạt dưới 43 FN và tối đa 59 FP |
|---|---:|---:|---|
| Logistic hai điểm và cao/rộng, điểm đã xử lý, học ngưỡng và giữ cờ | 55 | 58 | Không |
| LDA đặc trưng hai mạng, điểm đã xử lý, 0,5 và giữ cờ | 47 | 54 | Không |
| Ghép tuyến tính tối ưu độ nhạy dưới ràng buộc FP, điểm đã xử lý và giữ cờ | 58 | 63 | Không |
| Logistic bậc hai có tương tác, chọn theo độ nhạy, điểm đã xử lý và giữ cờ | 57 | 62 | Không |

Các hàng là cấu hình cụ thể. Những đối chứng và ngưỡng khác nằm trong từng bảng summary.csv. LDA ở ngưỡng 0,5 có cờ đạt Accuracy 90,51% nhưng bỏ sót nhiều hơn bốn ca so với 43/59. Vì vậy Accuracy cao hơn chưa đủ để đạt mục tiêu nghiên cứu.

Trong phép kiểm tra sau khi biết nhãn, họ ghép tuyến tính không âm trên hai điểm đã xử lý có cờ vẫn chỉ đạt 43/59 khi giữ tối đa 59 FP. Kết quả này giới hạn ở dãy điểm và họ quy tắc được khảo sát. Không suy ra mọi cách ghép phi tuyến hoặc mọi mô hình tương lai đều không thể tốt hơn.

## Phương pháp thống kê và hạn chế

Các vòng ghép cuối dùng nhóm người giữ lại bên trong từng phần CNN gốc. Người học cách ghép và người được chấm dùng cùng bộ trọng số CNN theo hồ sơ chưa học trên họ. Những vòng cần chọn mức co dùng thêm vòng trong. Hệ số, chuẩn hóa và ngưỡng không được chọn bằng nhãn của nhóm đang chấm.

Tuy nhiên nhóm đã xem lỗi trên toàn bộ BUS-BRA để định hình nhiều quy tắc trước đó. Kiểm tra chéo ở các vòng sau không xóa lịch sử này. Toàn bộ kết quả cuối được trình bày là thăm dò nội bộ.

Các bảng paired.csv ghi số ca mới đúng/sai, McNemar và khoảng bootstrap với dự đoán cố định. Bootstrap lấy mẫu lại theo người và lớp trong phần CNN, không bao gồm toàn bộ bất định khi lựa chọn phương pháp hoặc học lại. Những lần chia lại sử dụng cùng người.

Trên BrEaST, hệ gốc đạt 74,60% (9 FN/55 FP trong 98 ác/154 lành), quy tắc giãn và bất đồng đạt 75,79% (10/51). Chưa thử quy trình đầy đủ có chỉnh sáng và tương phản trên bộ này. Khác biệt còn liên quan thành phần mẫu, số ảnh mỗi người và cách gộp bộ trọng số, chưa tách được tác động của thiết bị. Không đưa kết quả ngoài bộ làm bằng chứng đã xác nhận khả năng khái quát.

## Nội dung được đưa lên Git

- Bảng số liệu tổng hợp và chỉ số theo cấu hình.
- Kế hoạch các phép thử và ảnh chụp mã nguồn dưới dạng tệp Python.
- [manifest.json](manifest.json) ghi đường dẫn nguồn tương đối và SHA-256.
- Mã kiểm tra tổng hợp [check_busbra_closeout.py](../../scripts/check_busbra_closeout.py) nằm trong thư mục scripts ở gốc repo.

Để chạy kiểm tra tổng hợp từ gốc repo, dùng lệnh sau.

~~~bash
python scripts/check_busbra_closeout.py
~~~

Các tệp Python trong sáu thư mục nghiên cứu là bản lưu mã đã dùng trong dự án làm việc. Chúng phụ thuộc các tệp đầu vào, điểm theo người, thư mục modules và môi trường ở dự án nghiên cứu gốc. Repo này chưa chứa toàn bộ môi trường để chạy lại CNN hoặc mọi thí nghiệm từ đầu. Chỉ phép kiểm tra số liệu tổng hợp chạy độc lập bằng thư viện chuẩn Python. Không mô tả snapshot mã là pipeline tái lập hoàn chỉnh.

Không đưa ảnh gốc, dữ liệu theo người, vector đặc trưng, trọng số CNN, thư trao đổi hoặc thông tin đăng nhập vào bản cập nhật. Các tài nguyên đó vẫn được lưu tại môi trường nghiên cứu theo điều kiện truy cập ban đầu.

## Quan hệ với hồ sơ M1–M4 đã có

[reports/final_report.md](../final_report.md) là báo cáo của hướng hình dạng và hồi quy mức xám trước đây, bao gồm các phép thử BrEaST/QAMEBI. Nội dung đó được giữ để bảo toàn lịch sử. Không ghép các kết quả của hai hướng thành một thí nghiệm chung.

Bản tổng kết hiện tại ghi trạng thái kết thúc chuỗi nghiên cứu R18 + R50. Dừng thí nghiệm không đồng nghĩa đã hoàn tất review độc lập của thành viên hay duyệt của giảng viên.
