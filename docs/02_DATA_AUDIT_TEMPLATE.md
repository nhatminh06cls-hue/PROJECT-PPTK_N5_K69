# 02. Kiểm toán dữ liệu

> Ví dụ đã điền: [02_DATA_AUDIT_TEMPLATE.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/02_DATA_AUDIT_TEMPLATE.md)

| Mục đích | Đánh giá nguồn gốc, quyền sử dụng và chất lượng trước khi phân tích |
|---|---|
| Chuẩn đầu ra | CLO2 |
| Hạn | M2 (tuần 8) |

Thay mỗi `[ĐIỀN ...]` bằng nội dung. Mục không áp dụng ghi `Không áp dụng — <lý do>`.

## Danh mục và nguồn gốc

**Danh mục dữ liệu** (tệp, định dạng, dung lượng, số bản ghi, số biến)

BUS-BRA: 1.875 ảnh PNG và mask của 1.064 bệnh nhân (722 lành, 342 ác), kèm CSV. BrEaST: 256 ảnh PNG và nhãn/mô tả, chọn 252 ca có tổn thương (154 lành, 98 ác). QAMEBI: 232 cặp BMP/TIF (109 lành, 123 ác) trong hai ZIP khoảng 40,6 và 58,1 MB. Mỗi cặp cung cấp ảnh siêu âm và mask tổn thương. Dữ liệu phân tích có nhãn nhị phân và tối đa bốn đặc trưng.

**Nguồn gốc** (nơi thu thập, thời gian, cách lấy)

BUS-BRA thu tại Instituto Nacional de Câncer, Rio de Janeiro, bằng bốn loại máy, có nhãn được xác nhận bằng sinh thiết. BrEaST là bộ ảnh tuyển chọn do Pawłowska và cộng sự cung cấp qua TCIA, tham chiếu chẩn đoán từ sinh thiết hoặc hồ sơ theo dõi theo phương pháp bài báo. QAMEBI dùng nhãn do tác giả phát hành. Ngày phát hành và đường dẫn xem [manifest](../data/manifest.yml).

**Giấy phép và quyền phân phối lại** (giấy phép, DUA; khai cả trong data/manifest.yml)

BUS-BRA và BrEaST công bố CC BY 4.0. QAMEBI công bố CC BY-NC 4.0 và yêu cầu ghi nguồn. Repo chỉ dùng số liệu tổng hợp và đường dẫn tới nguồn tải của tác giả.

**Tình trạng ẩn danh** (đã loại định danh nào, ai xác nhận)

Các nguồn phát hành ảnh đã loại định danh trực tiếp theo mô tả công bố. Nhóm giữ mã gốc ở môi trường xử lý để ghép và kiểm tra trùng. QAMEBI có mã ảnh tổn thương, thiếu mã bệnh nhân giúp kiểm tra cụm. Chưa thực hiện đánh giá độc lập nguy cơ tái định danh toàn bộ ảnh.

## FAIR

**Findable** (định danh, DOI, mô tả)

Bài mô tả và kho phát hành được gắn DOI hoặc liên kết ổn định trong [manifest](../data/manifest.yml).

**Accessible** (cách truy cập, điều kiện)

Tải từ Zenodo, TCIA và trang QAMEBI theo điều kiện của nguồn. Mã tái lập và kết quả tổng hợp có trong repo.

**Interoperable** (định dạng mở, đơn vị, từ điển biến)

Ảnh PNG hoặc BMP, mask PNG hoặc TIF, nhãn nhị phân. Đặc trưng mức xám quy về thang 0–1 sau chuẩn hóa. Trường của bảng tổng hợp được định nghĩa tại [từ điển dữ liệu](../data/data_dictionary.csv).

**Reusable** (siêu dữ liệu, điều kiện tái sử dụng)

Lưu nguồn, biến đổi, phiên bản và điều kiện tải. Mô tả khác biệt giữa nhãn tham chiếu và cách khoanh tổn thương theo nguồn để người dùng đánh giá tính tương thích.

## Chất lượng

**Dữ liệu thiếu** (tỷ lệ theo biến, cơ chế MCAR, MAR, MNAR và căn cứ)

Chỉ phân tích trường hợp có nhãn lành/ác và mask hợp lệ. Bốn ảnh BrEaST bình thường nằm ngoài quần thể nghiên cứu. Không bù ảnh, mask hay nhãn. QAMEBI thiếu mã bệnh nhân ở cấp bộ dữ liệu. Chưa đủ căn cứ phân loại cơ chế MCAR/MAR/MNAR cho thông tin không được phát hành.

**Ngoại lai và lỗi thiết bị** (cách phát hiện và quyết định xử lý)

Kiểm tra khớp kích thước, mask hợp lệ và diện tích dương, nhãn, trùng pixel chính xác. Giữ các giá trị hợp lệ ở hai đầu phân bố. Báo theo từng nguồn để quan sát khác biệt thiết bị và quy trình thu nhận.

**Nhật ký làm sạch** (mỗi quy tắc, số bản ghi bị ảnh hưởng)

BUS-BRA lấy ảnh có ID nhỏ nhất mỗi bệnh nhân trong từng phân vùng: 681 phát triển, 212 kiểm tra, 171 validation. BrEaST loại 4 ảnh bình thường, còn 252. QAMEBI ghép hợp lệ 232/232 cặp, loại 0 ảnh. Đối chiếu ảnh xám theo hash với 2.131 ảnh nguồn BUS-BRA/BrEaST, không có trùng pixel chính xác trong kiểm tra gốc. Notebook 01 kiểm tra lại tổng nhãn và miền giá trị của bảng tổng hợp.

## Tiêu chí đạt

- Mọi quyết định làm sạch truy vết được tới mã.
- Từ điển dữ liệu khớp tên cột.

## Lỗi thường gặp

- Xoá ngoại lai không ghi lý do.
- Coi dữ liệu tải được là dữ liệu được phép phân phối lại.
