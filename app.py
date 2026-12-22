import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
# 1. Tiêu đề
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Dữ liệu 10 sinh viên
data = {
    'Ho_ten': ['Ánh', 'Bình', 'Châu', 'Dương', 'Đạt', 'Minh', 'Ngân', 'Ly', 'Khoa', 'Phi'],
    'Diem_chuyen_can': [7, 6, 7, 8, 6, 8, 9, 5, 7, 8],
    'Diem_giua_ky': [8, 8, 8, 9, 7, 8, 8, 6, 5, 4],
    'Diem_cuoi_ky': [9, 8, 10, 10, 9, 7, 8, 7, 6, 7]
}

# Tạo DataFrame & Tính toán
df = pd.DataFrame(data)
df['Tong_ket'] = (df['Diem huyen can'] * 0.2 + df['Diem giua ky'] * 0.3 + df['Diem cuoi ky'] * 0.5).round(2)

def phan_loai(diem)
 if diem >= 8.5: return "Học lực giỏi"
 elif  diem >= 7: return "Học lực khá"
 elif  diem >= 5: return "Học lực trung bình"
 else: return "Học lực yếu"
df['Xep_loai'] = df['Tong_ket'].apply(phan_loai)

# 2. Bảng điểm
st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)

#3. Thống kê
st.subheader("Thống kê")
st.write("Điểm trung bình của lớp:", df['Tong_ket'].mean().round(2))
st.write("Sinh viên đạt điểm cao nhất:", df.loc[df['Tong_ket'].idxmax(), 'Ho_ten'], "-", df.loc[df['Tong_ket'].idxmax(), 'Tong_ket'], "điểm")
st.write("Sinh viên đạt điểm thấp nhất:", df.loc[df['Tong_ket'].idxmin(), 'Ho_ten'], "-", df.loc[df['Tong_ket'].idxmin(), 'Tong_ket'], "điểm")
st.write("Số sinh viên đạt:", (df['Tong_ket'] >= 5).sum(), "/", len(df))

#4. Tra cứu
st.subheader("Tra cứu")
selected_name = st.selectbox("Chọn tên sinh viên:", df['Ho_ten'])
selected_row = df[df['Ho_ten'] == selected_name]
st.write("Thông tin sinh viên:", selected_row)
st.write("Điểm chuyên cần:", selected_row['Dien chuyen can'].values[0])
st.write("Điểm giữa kỳ:", selected_row['Diem giua ky'].values[0])
st.write("Điểm cuối kỳ:", selected_row['Diem cuoi ky'].values[0])
st.write("Điểm tổng kết:", selected_row['Diem tong_ket'].values[0])
st.write("Xếp loại:", selected_row['Xep_loai'].values[0])

# 5.Biểu đồ cột
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 6))
ax.bar_chart(df['Ho_ten'], df['Tong_ket'], color='skyblue')
ax.set_title('Điểm tổng kết của từng sinh viên')
ax.set_xlabel('Họ và tên')
ax.set_ylabel('Điểm tổng kết')
ax.set_ylim(0,10)
ax.grid(axis='y', linestyle='--', alpha=0.7)
for index, value in enumerate(df['Tong_ket']):
    ax.text(index, value + 0.2, str(value), ha='center', fontweight='bold')
  st.pyplot(fig)

# 6. Họ và tên & MSSV ở footer
st.markown("---")
st.caption("Người thực hiện: [Trần Khánh Ngọc] - MSSV: [082308011579]")


