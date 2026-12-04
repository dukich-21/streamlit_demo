from hashlib import sha256
from io import BytesIO
from pathlib import Path

import pandas as pd
import streamlit as st

from lp_solver.lp_solver import giai_quy_hoach_tuyen_tinh


CAU_HINH_CHE_DO = {
    "Sản xuất xưởng quế": {
        "file": "que.csv",
        "don_vi_bien": "túi",
        "don_vi_muc_tieu": "VNĐ/tuần",
    },
    "Chạy xe công nghệ (Be)": {
        "file": "bee.csv",
        "don_vi_bien": "giờ",
        "don_vi_muc_tieu": "VNĐ/tuần",
    },
}

st.set_page_config(page_title="Bộ giải quy hoạch tuyến tính", page_icon="📊", layout="wide")
st.title("Bộ giải quy hoạch tuyến tính")
st.write("Tối ưu hóa phân bổ nguồn lực với các ràng buộc tuyến tính.")

che_do = st.selectbox("Chọn bài toán", options=list(CAU_HINH_CHE_DO))
thong_so = CAU_HINH_CHE_DO[che_do]
file_tai_len = st.file_uploader("Tải file cấu hình CSV (không bắt buộc)", type=["csv"])

if file_tai_len is None:
    df = pd.read_csv(Path(__file__).with_name(thong_so["file"]))
    ma_tep = "sample"
else:
    noi_dung = file_tai_len.getvalue()
    try:
        df = pd.read_csv(BytesIO(noi_dung))
    except (UnicodeDecodeError, pd.errors.EmptyDataError, pd.errors.ParserError) as error:
        st.error(f"Không đọc được file CSV: {error}")
        st.stop()
    ma_tep = sha256(noi_dung).hexdigest()[:12]

st.caption(
    "Bảng cần có cột tên yếu tố, một hoặc nhiều cột biến quyết định, "
    "cột loại ràng buộc và cột giới hạn. Hàng cuối là hàm mục tiêu (MAX)."
)

df_chinh_sua = st.data_editor(
    df,
    key=f"tham_so_{che_do}_{ma_tep}",
    width="stretch",
    hide_index=True,
    num_rows="fixed",
)

col_ket_qua, col_tai_mau = st.columns(2)
with col_ket_qua:
    giai_bai_toan = st.button("Tối ưu hóa", type="primary", width="stretch")
with col_tai_mau:
    st.download_button(
        "Tải CSV mẫu",
        data=df.to_csv(index=False).encode("utf-8-sig"),
        file_name=thong_so["file"],
        mime="text/csv",
        width="stretch",
    )

if giai_bai_toan:
    if len(df_chinh_sua) < 2 or len(df_chinh_sua.columns) < 4:
        st.error("Bảng cần có ít nhất hai hàng và bốn cột.")
        st.stop()
    if str(df_chinh_sua.iloc[-1, -2]).strip().upper() != "MAX":
        st.error("Hàng cuối của bảng phải là hàm mục tiêu và có loại MAX.")
        st.stop()

    ket_qua = giai_quy_hoach_tuyen_tinh(
        df=df_chinh_sua,
        don_vi_bien=thong_so["don_vi_bien"],
        don_vi_muc_tieu=thong_so["don_vi_muc_tieu"],
    )
    if not ket_qua["success"]:
        st.error(ket_qua["message"])
    else:
        st.success("Tìm thấy phương án tối ưu.")
        st.metric(
            "Giá trị mục tiêu tối đa",
            f"{ket_qua['gia_tri_toi_uu']:,.0f} {ket_qua['don_vi_muc_tieu']}",
        )
        bang_ket_qua = pd.DataFrame(
            [
                {
                    "Biến quyết định": ten,
                    f"Phân bổ ({ket_qua['don_vi_bien']})": (
                        f"{gia_tri:.0f}"
                        if ket_qua["don_vi_bien"] == "túi"
                        else f"{gia_tri:.1f}"
                    ),
                }
                for ten, gia_tri in ket_qua["phan_bo"].items()
            ]
        )
        st.dataframe(bang_ket_qua, hide_index=True, width="stretch")
        st.download_button(
            "Tải kết quả CSV",
            data=bang_ket_qua.to_csv(index=False).encode("utf-8-sig"),
            file_name="ket_qua_toi_uu.csv",
            mime="text/csv",
        )
