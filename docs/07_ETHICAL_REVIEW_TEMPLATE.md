# 07. Đánh giá đạo đức

> Ví dụ đã điền: [07_ETHICAL_REVIEW_TEMPLATE.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/07_ETHICAL_REVIEW_TEMPLATE.md)

| Mục đích | Sàng lọc sớm quyền dùng dữ liệu, rồi đánh giá đầy đủ |
|---|---|
| Chuẩn đầu ra | CLO7 |
| Hạn | Phần A: M2; phần B: M4 |

Thay mỗi `[ĐIỀN ...]` bằng nội dung. Mục không áp dụng ghi `Không áp dụng — <lý do>`.

## Phần A. Sàng lọc

**Có dữ liệu về người không** (loại dữ liệu)

Có. Phân tích thứ cấp hồi cứu ảnh siêu âm và nhãn đã công bố. Nhóm không tuyển người, can thiệp hoặc liên hệ bệnh nhân.

**Quyền sử dụng và chấp thuận** (giấy phép, hội đồng đạo đức, chấp thuận tham gia)

Dùng theo điều khoản tại các kho được liệt kê trong manifest. Hồ sơ nguồn mô tả quản lý đạo đức của nghiên cứu gốc. Tài liệu này là sàng lọc hồi cứu của nhóm. Chưa đối chiếu quyết định riêng của trường dành cho đồ án.

**Nguy cơ định danh** (biến có thể tái định danh và cách xử lý)

Ảnh và metadata có thể còn dấu hiệu liên kết. Giữ dữ liệu gốc và đầu ra cấp ảnh ngoài Git. Chỉ đưa lên chỉ số tổng hợp và mã xử lý.

## Phần B. Đánh giá đầy đủ

**Riêng tư và bảo mật** (biện pháp đã thực hiện theo quy định áp dụng)

Ảnh, mask, metadata cấp ca và điểm riêng nằm ngoài repo công khai. Repo có số đếm theo bộ, hệ số và mã. Tập gốc tải từ nguồn cấp phép, có ghi nguồn. Tài khoản nhóm cần kiểm tra quyền truy cập theo hướng dẫn của học phần.

**Công bằng và sai lệch** (kết quả theo phân nhóm, giới hạn cỡ mẫu phân nhóm)

Phân tích theo bộ ảnh cho thấy mức cải thiện khác nhau. Chưa đủ dữ liệu đồng nhất để đánh giá theo tuổi, thiết bị và nhóm chẩn đoán hiếm trên toàn bộ nguồn. Khác biệt theo nguồn có thể phản ánh nhiều yếu tố cùng lúc.

**An toàn khi triển khai** (vai trò hỗ trợ, giám sát của người chuyên môn)

Kết quả dùng trong đồ án thống kê. Dùng trong thực hành cần thẩm định tiền cứu trên quần thể đích, xem ảnh hưởng của người vẽ mask, chốt ngưỡng trước đánh giá và có giám sát chuyên môn.

## Tiêu chí đạt

- Phần A hoàn thành trước khi phân tích dữ liệu về người.

## Lỗi thường gặp

- Cho rằng bỏ tên là đã ẩn danh.
- Kết luận công bằng từ phân nhóm quá nhỏ.
