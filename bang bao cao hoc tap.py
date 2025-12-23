import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(page_title="Báo cáo học tập", layout="wide")

# ----- THÔNG TIN CHUNG -----
st.title("📘 BÁO CÁO HỌC TẬP")

with st.expander("ℹ️ Thông tin học sinh", expanded=True):
    student_name = st.text_input("Tên học sinh", "Bé A")
    age = st.text_input("Tuổi", "5 tuổi")
    period = st.text_input("Thời gian", "Tháng 12/2025")

# ----- DỮ LIỆU BUỔI HỌC -----
st.subheader("📅 Báo cáo từng buổi")

if "data" not in st.session_state:
    st.session_state.data = pd.DataFrame(
        columns=["Ngày", "Nội dung học", "Kỹ năng", "Đánh giá", "Nhận xét"]
    )

with st.form("add_lesson"):
    col1, col2 = st.columns(2)
    with col1:
        lesson_date = st.date_input("Ngày học", date.today())
        content = st.text_input("Nội dung học")
    with col2:
        skills = st.text_input("Kỹ năng")
        progress = st.selectbox("Đánh giá", ["Xuất sắc", "Tốt", "Khá", "Cần cố gắng"])
    note = st.text_area("Nhận xét")

    submitted = st.form_submit_button("➕ Thêm buổi học")

    if submitted:
        new_row = {
            "Ngày": lesson_date.strftime("%d/%m/%Y"),
            "Nội dung học": content,
            "Kỹ năng": skills,
            "Đánh giá": progress,
            "Nhận xét": note
        }
        st.session_state.data = pd.concat(
            [st.session_state.data, pd.DataFrame([new_row])],
            ignore_index=True
        )

st.dataframe(st.session_state.data, use_container_width=True)

# ----- THỐNG KÊ -----
st.subheader("📊 Tổng kết nhanh")
col1, col2 = st.columns(2)

with col1:
    st.metric("Buổi học", len(st.session_state.data))

with col2:
    if len(st.session_state.data) > 0:
        st.metric(
            "Buổi học tốt trở lên",
            len(st.session_state.data[st.session_state.data["Đánh giá"].isin(["Xuất sắc", "Tốt"])])
        )

st.caption("📌 Báo cáo được cập nhật sau mỗi buổi học")
