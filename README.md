# Ảnh hưởng của xử lý ảnh và cách ghép R18 + R50 trên siêu âm vú

**PROJECT-PPTK_N5_K69 — Đã dừng mở rộng nghiên cứu ngày 15/12/2026.**

Bản cập nhật cuối nằm trong [tổng kết BUS-BRA](reports/closeout_20261215/README.md). Có bảng số liệu tổng hợp, kế hoạch thí nghiệm, mã nguồn đã dùng và phép kiểm tra chạy bằng thư viện chuẩn Python.

Mốc hệ hiện tại là 43 ca ác bị bỏ sót và 59 ca lành báo nhầm trên 1.064 người (90,41%). Đây là kết quả thăm dò sau nhiều lần xem dữ liệu. Các phép ghép logistic, LDA, tối ưu có ràng buộc và logistic bậc hai mới nhất chưa giảm bỏ sót mà giữ báo nhầm không tăng.

~~~bash
python scripts/check_busbra_closeout.py
~~~

## Hồ sơ hướng hình dạng trước đây

Các mục dưới đây giữ lại hồ sơ M1–M4 của hướng hình dạng và hồi quy mức xám. Chúng thuộc nhánh phân tích trước, không ghép với thí nghiệm ensemble thành một kết quả chung.

Mẫu dự án học phần **Thống kê Y sinh và Khoa học Dữ liệu (BSDS)**.

> ### Mới bắt đầu? Đọc [QUICKSTART.md](QUICKSTART.md)
> Việc theo từng mốc: [M1](docs/milestones/M1.md) · [M2](docs/milestones/M2.md) · [M3](docs/milestones/M3.md) · [M4](docs/milestones/M4.md) | [Lỗi thường gặp](docs/FAQ.md) | [Dự án ví dụ](https://github.com/fossbk-spec/bsds-project-template/tree/example)
>
> Tạo repo nhóm bằng **Use this template**, chọn **Private**. **Không đưa dữ liệu bệnh nhân, thông tin cá nhân, dữ liệu có thoả thuận truy cập hoặc khoá bí mật lên GitHub.**
> Sau khi tạo repo nhóm, xoá khối này và thay tiêu đề.

## 1. Mục tiêu dự án
Định lượng thay đổi độ đặc hiệu khi thêm một đặc trưng hình dạng vào hồi quy logistic dựa trên mức xám, ở độ nhạy tối thiểu 90%. Tổn thương đã có vùng khoanh và nhãn tham chiếu. So sánh theo cặp trên cùng ảnh. [Câu hỏi nghiên cứu](docs/01_CLINICAL_QUESTION_TEMPLATE.md).

## 2. Mô tả dữ liệu
BUS-BRA dùng để phát triển hai công thức trên 681/1.064 bệnh nhân. BrEaST có 252 ca đủ điều kiện và QAMEBI có 232 ảnh tổn thương. Biến đầu vào gồm trung vị, khoảng tứ phân vị, tỷ lệ pixel bằng 0 và phần diện tích bao lồi nằm ngoài mask. Dữ liệu gốc được lấy từ các nguồn có giấy phép CC BY 4.0 (BUS-BRA, BrEaST) và CC BY-NC 4.0 (QAMEBI). [Nguồn và điều kiện truy cập](data/manifest.yml).

## 3. Quy trình làm việc
Dữ liệu thô → `notebooks/01_cleaning` → `02_eda` → `03_inference` → `reports/`.

`run.py data` lập bảng CSV từ số liệu tổng hợp đã lưu. Ba notebook kiểm tra đếm ca, mô tả mẫu, tính lại độ nhạy/đặc hiệu và vẽ chênh lệch độ đặc hiệu với KTC. Mã tái lập phép thử QAMEBI từ ảnh nguồn dùng hồi quy BUS-BRA đã cố định. [Cách chạy](data/README.md).

## 4. Cài đặt và thực thi
Cần Python 3.12 trở lên và Git (hoặc dùng GitHub Codespaces). Chạy được trên Windows, macOS, Linux.

```bash
python run.py setup       # cài đặt, chạy một lần
python run.py data        # lấy hoặc sinh dữ liệu
python run.py analysis    # chạy notebook theo thứ tự
python run.py check       # kiểm tra theo mốc trong project.yml; thêm M1..M4 để chọn mốc
python run.py report      # sinh báo cáo tiến độ
```

Kết quả mỗi mục kiểm tra là `ĐẠT`, `LỖI` hoặc `CHƯA KIỂM TRA`.

## 5. Giới hạn của nghiên cứu
Kết quả áp dụng cho ảnh đã có mask. Mức cải thiện khác nhau giữa các bộ. Hai ngưỡng khóa từ BUS-BRA dẫn tới số ca bỏ sót khác nhau ở QAMEBI. Thiếu mã bệnh nhân ở QAMEBI nên chưa kiểm tra được độc lập theo bệnh nhân. Dự án là phân tích hồi cứu cho học phần, cần đánh giá tiền cứu trước khi suy rộng. [Báo cáo cuối](reports/final_report.md).

---

## Lộ trình nộp

| Mốc | Tuần | Biểu mẫu và sản phẩm |
|---|---|---|
| M1 | 4 | `01` bản ý tưởng |
| M2 | 8 | `01`, `02`, `03`, `05`, kế hoạch `04`, sàng lọc đạo đức `07` phần A |
| M3 | 12 | Cập nhật `04`, `05`; nháp `06`; phát hành `v0.5.0` |
| M4 | 15 | `06`, `07` đầy đủ, `08`, khai báo AI, sổ tuyên bố; phát hành `v1.0.0` |

Trường cần điền có dạng `[ĐIỀN Mx: ...]`, trong đó `Mx` là mốc phải hoàn thành. Mục không áp dụng ghi `Không áp dụng — <lý do>`.

Xem [CONTRIBUTING.md](CONTRIBUTING.md), [rubric](docs/RUBRIC.md) và [checklist nộp bài](docs/SUBMISSION_CHECKLIST.md).

## Chuyển dự án thành case study
Điền `reports/case_study/`, rồi chạy `python run.py export`. Script từ chối nếu thiếu: đồng ý công bố của mọi thành viên; dữ liệu được phép phân phối lại; `python run.py check M4` đạt toàn bộ; giảng viên duyệt. Dự án không bắt buộc trở thành case study.

Mã ghi hình và kết quả phải lấy đường dẫn từ `src/paths.py` (`FIGURES`, `REPORT`) để chạy được trong gói đã xuất.

## Giấy phép
Mã nguồn của mẫu: MIT (`LICENSE`). Biểu mẫu và tài liệu: CC BY 4.0 (`LICENSE-docs`). Chi tiết: [LICENSE_NOTES.md](LICENSE_NOTES.md).
