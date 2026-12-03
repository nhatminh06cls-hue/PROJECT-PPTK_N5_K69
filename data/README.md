# Dữ liệu

Repo chứa số đếm và thống kê theo bộ ảnh. Ảnh, mask, bảng mã bệnh nhân và điểm từng ca được giữ ngoài Git. [Nguồn và giấy phép](manifest.yml).

## Chạy bảng phân tích

Chạy từ thư mục gốc bằng Python 3.12 trở lên.

```shell
python run.py setup
python run.py data
python run.py analysis
python run.py check
```

Tệp nguồn tổng hợp [shape_evaluation.json](summary/shape_evaluation.json) lưu kết quả bootstrap và số đếm đã kiểm chứng. `run.py data` kiểm tra số đếm và sinh CSV. Notebook tái tính tỷ lệ từ số đếm và đọc KTC đã lưu. Cần ZIP gốc để tính lại KTC cấp ảnh của QAMEBI.

## Chạy lại phép thử QAMEBI từ ảnh

Tải `Benign.zip` và `Malignant.zip` từ [trang tác giả](https://qamebi.com/breast-ultrasound-images-database/), đặt vào `data/raw/QAMEBI/` hoặc chỉ định thư mục khác bằng `--input`. Giữ tên và nội dung ZIP gốc. Quyền sử dụng QAMEBI theo CC BY-NC 4.0.

```shell
python -m pip install "numpy>=2,<3" "Pillow>=11,<14"
python scripts/reproduce_qamebi.py
```

Script kiểm tra SHA-256, ghép cặp ảnh/mask, tính bốn biến, áp hai [công thức BUS-BRA đã khóa](summary/frozen_busbra_models.json), rồi chạy lại 5.000 bootstrap. Số đếm, AUC và KTC phải khớp JSON tổng hợp. Script xuất Brier và các nhóm xác suất mô tả ra terminal. Phép chạy này có phạm vi QAMEBI với hệ số đã khóa. Kết quả BUS-BRA và BrEaST trong repo được đối chiếu từ số liệu tổng hợp của lần phân tích gốc.
