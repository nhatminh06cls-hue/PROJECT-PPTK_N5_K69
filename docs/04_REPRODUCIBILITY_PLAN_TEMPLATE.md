# 04. Kế hoạch tái lập

> Ví dụ đã điền: [04_REPRODUCIBILITY_PLAN_TEMPLATE.md](https://github.com/fossbk-spec/bsds-project-template/blob/example/docs/04_REPRODUCIBILITY_PLAN_TEMPLATE.md)

| Mục đích | Bảo đảm người khác chạy lại được từ dữ liệu thô |
|---|---|
| Chuẩn đầu ra | CLO6 |
| Hạn | Kế hoạch M2; cập nhật M3 |

Thay mỗi `[ĐIỀN ...]` bằng nội dung. Mục không áp dụng ghi `Không áp dụng — <lý do>`.

## Quản lý

**Quy ước nhánh và commit** (theo CONTRIBUTING hoặc quy ước riêng)

Mỗi mốc có nhánh và PR review theo CONTRIBUTING. Gắn issue theo phần việc. Giữ phiên bản kế hoạch và tệp kết quả theo commit.

**Môi trường** (phiên bản Python, tệp khoá phiên bản)

Python 3.12+ với phiên bản thư viện trong `requirements.txt`. GitHub Actions chạy Python 3.13. Đường dẫn dữ liệu tương đối theo repo.

**Từ điển dữ liệu** (vị trí và người cập nhật; xem data/data_dictionary.csv)

`data/data_dictionary.csv` mô tả bảng tổng hợp dùng ở M3. Dự kiến TV1 kiểm toán nguồn và TV2 đối chiếu từ điển với bảng.

## Thực thi

**Trình tự chạy** (lệnh và notebook theo thứ tự)

Chạy `python run.py setup`, `python run.py data`, `python run.py analysis` rồi `python run.py check`. Notebook 01 kiểm tra dữ liệu, 02 mô tả và 03 tính tỷ lệ cùng chênh lệch. Tái lập từ ảnh gốc cần tải riêng và dùng hướng dẫn trong `data/README.md`.

**Hạt giống ngẫu nhiên** (mặc định 42)

Dùng seed của phân tích gốc. QAMEBI: 91301. BrEaST: 90812. Ghi số lần lặp 5.000 và cách lấy mẫu.

**Kết quả chạy lại trên máy sạch** (ai chạy, ngày, kết quả, khác biệt)

Ngày 03/12/2026, Codex chạy lại phép thử QAMEBI từ hai ZIP nguồn và mô hình đã khóa. 232 ca, độ nhạy/đặc hiệu, AUC và bốn KTC chênh lệch khớp kết quả lưu trong sai số số học 1e-10. CI thực thi ba notebook từ kernel sạch. Chờ một thành viên chưa viết mã xác nhận trên máy hoặc Codespace khác.

## Tiêu chí đạt

- Một thành viên không viết mã chạy lại được.

## Lỗi thường gặp

- Sửa dữ liệu bằng tay ngoài mã.
- Đường dẫn tuyệt đối trên máy cá nhân.
