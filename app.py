import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

data = {
    "Ho_ten": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [8.0, 8., 7.0, 9.5, 7.5, 6.5, 9.0, 7.0, 8.0, 9.5],
    "Giua_ky":    [7.5, 8.0, 6.5, 9.0, 7.0, 6.0, 8.5, 7.0, 7.5, 9.0],
    "Cuoi_ky":    [7.8, 8.3, 6.3, 9.2, 7.1, 5.7, 8.6, 6.8, 7.4, 9.4],
}

df = pd.DataFrame(data)
df["Tong_ket"] = (
    0.20 * df["Chuyen_can"]
    + 0.30 * df["Giua_ky"]
    + 0.50 * df["Cuoi_ky"]
).round(2)

def xep_loai(diem: float) -> str:
    if diem >= 8.5:
        return "Giỏi"
    if diem >= 7.0:
        return "Khá"
    if diem >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

st.subheader("Bảng điểm lớp")
df_display = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại",
})
st.dataframe(df_display, width="stretch", hide_index=True)

diem_tb = df["Tong_ket"].mean()
sv_max = df.loc[df["Tong_ket"].idxmax()]
sv_min = df.loc[df["Tong_ket"].idxmin()]
so_dat = int((df["Tong_ket"] >= 5.0).sum())

st.subheader("Thống kê lớp")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
c2.metric("Cao nhất", f"{sv_max['Ho_ten']} ({sv_max['Tong_ket']})")
c3.metric("Thấp nhất", f"{sv_min['Ho_ten']} ({sv_min['Tong_ket']})")
c4.metric("Số SV đạt", f"{so_dat}/{len(df)}")

st.subheader("Tra cứu chi tiết sinh viên")
ten_chon = st.selectbox("Chọn sinh viên", df["Ho_ten"].tolist())
sv = df[df["Ho_ten"] == ten_chon].iloc[0]

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Chuyên cần", sv["Chuyen_can"])
col2.metric("Giữa kỳ", sv["Giua_ky"])
col3.metric("Cuối kỳ", sv["Cuoi_ky"])
col4.metric("Tổng kết", sv["Tong_ket"])
col5.metric("Xếp loại", sv["Xep_loai"])

st.subheader("Biểu đồ điểm tổng kết")
df_plot = df.iloc[::-1]
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(df_plot["Ho_ten"], df_plot["Tong_ket"], color="#5B9BFA")
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_xlim(0, 10)
ax.set_xticks([0, 2.5, 5, 7.5, 10])
ax.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()
st.pyplot(fig)

st.markdown("---")
st.markdown(
    "<p style='font-size: 12px; color: gray; text-align: center;'>"
    "Người tạo ứng dụng: Võ Lý Thanh Ngân — MSSV: [082308012157]"
    "</p>",
    unsafe_allow_html=True,
)
