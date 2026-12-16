# 03. Tổng quan y văn

> Ví dụ đã điền: [03_LITERATURE_REVIEW_TEMPLATE.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/03_LITERATURE_REVIEW_TEMPLATE.md)

| Mục đích | Tổng hợp bằng chứng với trích dẫn đã kiểm chứng |
|---|---|
| Chuẩn đầu ra | CLO1, CLO7 |
| Hạn | M2 (tuần 8) |

Thay mỗi `[ĐIỀN ...]` bằng nội dung. Mục không áp dụng ghi `Không áp dụng — <lý do>`.

## Tìm kiếm

**Chiến lược tìm kiếm** (từ khoá, toán tử Boolean, cơ sở dữ liệu, ngày tìm)

Tra cứu có mục tiêu qua PubMed, trang tạp chí và kho tác giả ngày 03/12/2026. Từ khóa gồm tên BUS-BRA, BrEaST, QAMEBI và `breast ultrasound AND (morphological features OR radiomics OR preprocessing)`. Chọn bài gốc mô tả dữ liệu, đo hình dạng hoặc đánh giá chuẩn hóa mức xám. Phạm vi là tổng quan định hướng đồ án.

**Công cụ AI đã dùng** (công cụ, mục đích; ghi vào prompts/)

Codex hỗ trợ truy vấn và tóm tắt ban đầu. Các bài và trang phát hành được đối chiếu với DOI trong báo cáo nguồn. [Nhật ký](../prompts/PROMPT_LOG.md).

**Cách kiểm chứng trích dẫn** (đối chiếu thủ công tác giả, năm, DOI, số liệu gốc)

Đối chiếu tiêu đề, tác giả, năm và DOI qua bản ghi bài báo gốc tại PubMed hoặc trang tạp chí. Số lượng nguồn dùng từ bài mô tả. Số lượng đủ điều kiện lấy từ kết quả kiểm toán của đồ án.

## Bằng chứng

**Ma trận bằng chứng** (bảng: Tác giả/Năm, Thiết kế, Cỡ mẫu, Phương pháp, Kết quả chính, Hạn chế, DOI)

| Nguồn | Thiết kế / cỡ mẫu | Kết quả liên quan và giới hạn | DOI |
|---|---|---|---|
| Gómez-Flores và cs., 2024 | Bộ dữ liệu có sinh thiết, 1.875 ảnh, 1.064 bệnh nhân | Có mask, nhãn, phân vùng và nhiều máy ở cùng một đơn vị thu nhận. Nguồn xây dựng mô hình đối chứng. | [10.1002/mp.16812](https://doi.org/10.1002/mp.16812) |
| Pawłowska và cs., 2024 | Bộ chuẩn BrEaST, 256 ảnh | Có mô tả hình thái, mask và nhãn. Một số phân nhóm bệnh hiếm có cỡ mẫu thấp. | [10.1038/s41597-024-02984-z](https://doi.org/10.1038/s41597-024-02984-z) |
| Abbasian Ardakani và cs., 2023 | QAMEBI, 232 ảnh tổn thương | Cung cấp ảnh và mask với 109 tổn thương lành, 123 ác. Thiếu mã bệnh nhân trong bản dùng để phân tích. | [10.1016/j.compbiomed.2022.106438](https://doi.org/10.1016/j.compbiomed.2022.106438) |
| Huang và cs., 2008 | 118 tổn thương, PCA/SVM, kiểm định chéo 10 fold | Đặc trưng hình thái đã được dùng để phân loại. Thiết kế và chỉ số khác phép so sánh theo cặp của nhóm. | [10.1002/uog.5205](https://doi.org/10.1002/uog.5205) |
| Duron và cs., 2021 | Nghiên cứu độ lặp lại radiomics giữa lát cắt | Chuẩn hóa cường độ và rời rạc hóa ảnh hưởng tới độ lặp lại. Kết cục là độ lặp lại, khác giá trị phân loại gia tăng. | [10.1016/j.diii.2021.10.004](https://doi.org/10.1016/j.diii.2021.10.004) |

**Khoảng trống** (điều y văn chưa trả lời)

Các bài trên cho cơ sở dùng mức xám và hình dạng. Đóng góp giới hạn của đồ án là lượng hóa giá trị bổ sung của đúng một biến hình dạng với đối chứng mức xám, cùng loại hồi quy, cùng ảnh, vùng độ nhạy cao và hai cách đặt ngưỡng khi chuyển bộ.

## Tiêu chí đạt

- 100% trích dẫn đã mở nguồn gốc để kiểm tra.
- Có DOI khi tài liệu có DOI.

## Lỗi thường gặp

- Chép trích dẫn do AI sinh ra.
- Trích số liệu từ tóm tắt mà không đọc bài.
