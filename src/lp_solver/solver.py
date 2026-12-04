import pandas as pd
import numpy as np
from scipy.optimize import linprog
from typing import Dict, Any

def giai_quy_hoach_tuyen_tinh(df: pd.DataFrame, don_vi_bien: str = "đơn vị", don_vi_muc_tieu: str = "VNĐ") -> Dict[str, Any]:
    """
    Hàm giải Quy hoạch tuyến tính (LP) chuẩn hóa cho mọi bài toán tối ưu nguồn lực.
    
    Cấu trúc DataFrame đầu vào bắt buộc:
    - Cột 0: Tên yếu tố / ràng buộc
    - Cột 1 đến n-3: Các biến quyết định (x1, x2, ...)
    - Cột n-2 ('Loai'): Dấu ràng buộc ('<=', '>=', riêng hàng cuối là 'MAX')
    - Cột n-1 ('Gioi_han'): Giá trị giới hạn nguồn lực (b)
    """
    if df is None or df.empty or len(df) < 2:
        return {"success": False, "message": "Dữ liệu bảng trống hoặc không đủ số hàng tối thiểu."}

    try:
        ten_bien = df.columns[1:-2].tolist()
        
        # Tách hàng mục tiêu (hàng cuối cùng)
        c = -df.iloc[-1, 1:-2].astype(float).values  # Đảo dấu vì linprog giải bài toán MIN

        # Tách các hàng ràng buộc (từ hàng đầu đến áp chót)
        rang_buoc_df = df.iloc[:-1]
        loai_rang_buoc = rang_buoc_df.iloc[:, -2].astype(str).str.strip().values
        he_so_A = rang_buoc_df.iloc[:, 1:-2].astype(float).values
        gioi_han_b = rang_buoc_df.iloc[:, -1].astype(float).values

        A_ub, b_ub = [], []

        for loai, hang_a, gia_tri_b in zip(loai_rang_buoc, he_so_A, gioi_han_b):
            if loai == "<=":
                A_ub.append(hang_a)
                b_ub.append(gia_tri_b)
            elif loai == ">=":
                # Nhân cả 2 vế với -1 để chuyển >= thành <= theo chuẩn của scipy
                A_ub.append(-hang_a)
                b_ub.append(-gia_tri_b)
            else:
                return {"success": False, "message": f"Ký hiệu loại ràng buộc không hợp lệ: '{loai}'. Chỉ dùng '<=' hoặc '>='."}

        # Giải bài toán bằng thuật toán HiGHS
        res = linprog(
            c=c,
            A_ub=np.array(A_ub),
            b_ub=np.array(b_ub),
            bounds=(0, None),  # Mọi biến quyết định >= 0
            method="highs"
        )

        if not res.success:
            return {
                "success": False,
                "message": "Không tìm thấy phương án khả thi (các ràng buộc đang mâu thuẫn hoặc quá chặt)."
            }

        # Đóng gói kết quả trả về
        chi_tiet = {
            ten: round(float(gia_tri), 2)
            for ten, gia_tri in zip(ten_bien, res.x)
        }

        return {
            "success": True,
            "phan_bo": chi_tiet,
            "gia_tri_toi_uu": round(float(-res.fun), 0),
            "don_vi_bien": don_vi_bien,
            "don_vi_muc_tieu": don_vi_muc_tieu,
            "message": "Tính toán tối ưu thành công."
        }

    except ValueError:
        return {"success": False, "message": "Lỗi định dạng: Các ô hệ số và giới hạn phải là số hợp lệ."}
    except Exception as e:
        return {"success": False, "message": f"Lỗi hệ thống: {str(e)}"}