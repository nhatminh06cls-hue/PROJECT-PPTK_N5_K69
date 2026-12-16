# 01. Câu hỏi lâm sàng

> Ví dụ đã điền: [01_CLINICAL_QUESTION_TEMPLATE.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/01_CLINICAL_QUESTION_TEMPLATE.md)

| Mục đích | Chuyển vấn đề y sinh thành câu hỏi trả lời được |
|---|---|
| Chuẩn đầu ra | CLO1 |
| Hạn | Ý tưởng M1 (tuần 4); hoàn thiện M2 (tuần 8) |

Thay mỗi `[ĐIỀN ...]` bằng nội dung. Mục không áp dụng ghi `Không áp dụng — <lý do>`.

## Bối cảnh

**Bối cảnh** (thực trạng y tế hoặc kỹ thuật và khoảng trống tri thức)

Ảnh siêu âm vú cho phép mô tả mức xám và đường viền của tổn thương. Độ sáng và tương phản có thể thay đổi giữa các lần thu nhận hoặc tiền xử lý ảnh. Hình dạng là đặc trưng đã được nghiên cứu trong siêu âm vú. Nhóm tập trung vào giá trị bổ sung của một phép đo hình dạng cụ thể so với mô tả mức xám, khi áp dụng cùng cách phân tích trên bộ ảnh khác. [Nghiên cứu về đặc trưng hình thái](https://doi.org/10.1002/uog.5205).

**Các bên liên quan** (ai hưởng lợi hoặc chịu tác động)

Nhóm nghiên cứu ảnh y sinh và bác sĩ chẩn đoán hình ảnh có thể dùng kết quả để đánh giá mức đóng góp của thông tin đường viền khi xây dựng phương pháp hỗ trợ phân loại tổn thương.

## Câu hỏi

**Quần thể** (đối tượng và tiêu chí chọn, loại)

Ảnh siêu âm vú có vùng tổn thương được khoanh sẵn (mask) và nhãn tham chiếu lành hoặc ác. Dùng BUS-BRA để phát triển công thức, dùng BrEaST và QAMEBI để đánh giá trên bộ ảnh khác. Chỉ nhận cặp ảnh và mask ghép được, mask có diện tích dương và có nhãn lành hoặc ác. Đơn vị phân tích là ảnh tổn thương. [BUS-BRA](https://doi.org/10.1002/mp.16812), [BrEaST](https://doi.org/10.1038/s41597-024-02984-z), [QAMEBI](https://doi.org/10.1016/j.compbiomed.2022.106438).

**Can thiệp hoặc phơi nhiễm** (PICO hoặc PECO; phép đo mới nếu là nghiên cứu đo lường)

Bổ sung vào hồi quy logistic một biến hình dạng tính từ mask: tỷ lệ diện tích của bao lồi nằm ngoài mask, bằng 1 trừ diện tích mask chia diện tích bao lồi. Bao lồi là vùng lồi nhỏ nhất bao kín mask.

**So sánh** (nhóm hoặc phương pháp tham chiếu)

Đối chứng dùng hồi quy logistic với ba biến tính trên pixel trong mask: trung vị mức xám, khoảng tứ phân vị và tỷ lệ pixel có mức xám bằng 0. Nhánh bổ sung dùng cùng ba biến và thêm biến hình dạng. Hai công thức được ước lượng trên cùng tập phát triển BUS-BRA và so theo cặp trên cùng các ảnh đánh giá.

**Kết cục** (biến đo, đơn vị, thời điểm)

Kết cục chính là chênh lệch độ đặc hiệu, tính bằng điểm phần trăm, giữa hai công thức tại điểm vận hành có độ đặc hiệu cao nhất với điều kiện độ nhạy ít nhất 90%, xác định riêng từ đường ROC của mỗi công thức trên từng bộ đánh giá. Độ nhạy là tỷ lệ tổn thương ác được nhận diện đúng. Độ đặc hiệu là tỷ lệ tổn thương lành được phân loại đúng. Nhãn tham chiếu do từng bộ dữ liệu cung cấp.

**Câu hỏi nghiên cứu** (một câu hỏi chính)

Trên ảnh siêu âm vú có vùng tổn thương đã khoanh và nhãn lành–ác, thêm một đặc trưng hình dạng vào mô hình hồi quy logistic dựa trên mức xám có làm tăng độ đặc hiệu ở mức độ nhạy từ 90% trở lên khi áp dụng sang bộ ảnh khác không?

## Giả thuyết và tác động

**Giả thuyết H0 và Ha** (nếu câu hỏi là ước lượng, nêu đại lượng cần ước lượng và ngưỡng chấp nhận)

Gọi ΔSp là độ đặc hiệu của nhánh thêm hình dạng trừ độ đặc hiệu đối chứng khi mỗi nhánh đạt độ nhạy ít nhất 90%. H0: ΔSp ≤ 0. Ha: ΔSp > 0. Báo ước lượng theo điểm phần trăm và KTC ghép cặp hai phía 95%. Tiêu chí thực hành của đồ án là ước lượng tăng ít nhất 5 điểm phần trăm với cận dưới KTC lớn hơn 0.

**Tác động kỳ vọng** (kết quả giúp cải thiện điều gì, trong giới hạn nào)

Ước lượng số báo dương tính giả có thể giảm khi giữ cùng mức phát hiện tổn thương ác trên bộ ảnh đánh giá. So thêm kết quả khi cố định ngưỡng từ BUS-BRA để nhận diện giới hạn chuyển ngưỡng.

## Tiêu chí đạt

- Câu hỏi có đủ quần thể, phép đo, so sánh, kết cục.
- Giả thuyết hoặc đại lượng ước lượng kiểm tra được.

## Lỗi thường gặp

- Câu hỏi quá rộng.
- Dùng ngôn ngữ nhân quả cho thiết kế quan sát.
