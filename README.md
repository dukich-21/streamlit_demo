# Bộ giải quy hoạch tuyến tính

Ứng dụng web dùng Streamlit để giải bài toán quy hoạch tuyến tính tối đa hóa.
Ứng dụng có hai cấu hình mẫu: sản xuất quế và phân bổ giờ chạy xe Be. Bạn có
thể chỉnh sửa bảng tham số, tải lên cấu hình CSV riêng, xem phương án tối ưu và
tải kết quả về máy.

## Yêu cầu

- Python 3.14 trở lên
- [uv](https://docs.astral.sh/uv/)

## Cài đặt và chạy

Tại thư mục dự án, cài các dependency:

```powershell
uv sync
```

Khởi chạy ứng dụng:

```powershell
uv run streamlit run src/lp_solver/app.py
```

Mở [http://localhost:8501](http://localhost:8501) trong trình duyệt.

## Định dạng file CSV

Chọn một cấu hình mẫu hoặc tải lên file CSV có cấu trúc sau:

| Cột | Nội dung |
| --- | --- |
| `Yeu_to` | Tên yếu tố hoặc ràng buộc |
| Một hoặc nhiều cột biến | Hệ số của từng biến quyết định |
| `Loai` | Loại ràng buộc: `<=`, `>=`; hàng cuối dùng `MAX` |
| `Gioi_han` | Giới hạn của ràng buộc; hàng mục tiêu có thể để `0` |

Mỗi hàng trước hàng cuối là một ràng buộc. Hàng cuối là hàm mục tiêu cần tối
đa hóa; mọi biến quyết định được giới hạn không âm. Hệ số và giới hạn phải là
số hợp lệ. Ví dụ:

```csv
Yeu_to,San_pham_A,San_pham_B,Loai,Gioi_han
Nguyen_lieu,2,1,<=,100
Loi_nhuan,30,20,MAX,0
```

Hai file mẫu có sẵn: [`que.csv`](src/lp_solver/que.csv) và
[`bee.csv`](src/lp_solver/bee.csv). Trong ứng dụng, nút **Tải CSV mẫu** tải
cấu hình của bài toán đang chọn; sau khi giải, bạn có thể tải bảng phân bổ tối
ưu dưới dạng CSV.

## Triển khai trên Streamlit Community Cloud

1. Đẩy mã nguồn lên một repository trên GitHub.
2. Tạo ứng dụng tại [share.streamlit.io](https://share.streamlit.io/).
3. Chọn repository và branch, đặt **Main file path** là
   `src/lp_solver/app.py`, rồi triển khai.
4. Chia sẻ URL ứng dụng do Streamlit cấp.

Các dependency được khai báo trong `pyproject.toml` và `requirements.txt`.
