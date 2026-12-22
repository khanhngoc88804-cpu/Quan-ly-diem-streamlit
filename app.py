import streamlit as st
import pandas as pd

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

data = {
    'Ho_ten': ['Ánh', 'Bình', 'Châu', 'Dương', 'Đạt', 'Minh', 'Ngân', 'Ly', 'Khoa', 'Phi'],
    'Diem_chuyen_can': [7, 6, 7, 8, 6, 8, 9, 5, 7, 8],
    'Diem_giua_ky': [8, 8, 8, 9, 7, 8, 8, 6, 5, 4],
    'Diem_cuoi_ky': [9, 8, 10, 10, 9, 7, 8, 7, 6, 7]
}

df = pd.DataFrame(data)
df['Tong_ket'] = (
    df['Diem_chuyen_can'] * 0.2 +
    df['Diem_giua_ky'] * 0.3 +
    df['Diem_cuoi_ky'] * 0.5
).round(2)

def phan_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df['Xep_loai'] = df['Tong_ket'].apply(phan_loai)

st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)

st.subheader("Thống kê")
st.write("Điểm trung bình của lớp:", df['Tong_ket'].mean().round(2))
st.write("Sinh viên điểm cao nhất:", df.loc[df['Tong_ket'].idxmax(), 'Ho_ten'], "-", df.loc[df['Tong_ket'].idxmax(), 'Tong_ket'], "điểm")
st.write("Sinh viên điểm thấp nhất:", df.loc[df['Tong_ket'].idxmin(), 'Ho_ten'], "-", df.loc[df['Tong_ket'].idxmin(), 'Tong_ket'], "điểm")
st.write("Số sinh viên đạt (>=5):", int((df['Tong_ket'] >= 5).sum()), "/", len(df))

st.subheader("Tra cứu")
selected_name = st.selectbox("Chọn tên sinh viên:", df['Ho_ten'])
row = df[df['Ho_ten'] == selected_name].iloc[0]
st.write("Điểm chuyên cần:", row['Diem_chuyen_can'])
st.write("Điểm giữa kỳ:", row['Diem_giua_ky'])
st.write("Điểm cuối kỳ:", row['Diem_cuoi_ky'])
st.write("Điểm tổng kết:", row['Tong_ket'])
st.write("Xếp loại:", row['Xep_loai'])

st.subheader("Biểu đồ điểm tổng kết")
chart = df.set_index('Ho_ten')[['Tong_ket']]
st.bar_chart(chart, use_container_width=True)

st.markdown("---")
st.caption("Người thực hiện: Trần Khánh Ngọc - MSSV: 082308011579")
