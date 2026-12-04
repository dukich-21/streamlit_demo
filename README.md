# Bộ giải quy hoạch tuyến tính

Ứng dụng Streamlit giải bài toán quy hoạch tuyến tính tối đa hóa. Có sẵn ví dụ
tối ưu sản xuất quế và phân bổ giờ chạy xe Be; có thể tải CSV riêng, sửa bảng
tham số trực tiếp, xem và tải kết quả.

## Chạy trên máy

Cần Python 3.14 trở lên và [uv](https://docs.astral.sh/uv/).

```powershell
uv sync
uv run streamlit run src/lp_solver/app.py
```

Mở địa chỉ `http://localhost:8501` trong trình duyệt.

## Chạy bằng Docker

```powershell
docker compose up --build
```

Mở `http://localhost:8501`.

## Đưa lên GitHub và chia sẻ ứng dụng

1. Tạo repository trên GitHub và đẩy mã nguồn lên đó:

   ```powershell
   git add .
   git commit -m "Chuyển ứng dụng sang Streamlit"
   git branch -M main
   git remote add origin https://github.com/<ten-tai-khoan>/<ten-repository>.git
   git push -u origin main
   ```

   Nếu repository đã có remote, bỏ qua lệnh `git remote add origin`.
2. Mở [share.streamlit.io](https://share.streamlit.io/), đăng nhập bằng GitHub
   và chọn **Create app**.
3. Chọn repository/branch vừa đẩy, đặt **Main file path** là
   `src/lp_solver/app.py`, sau đó deploy.
4. Chia sẻ URL ứng dụng do Streamlit cấp.

Các thư viện triển khai được khai báo trong `pyproject.toml` và
`requirements.txt`.