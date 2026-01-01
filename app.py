import streamlit as st
import google.generativeai as genai
import pandas as pd

# Cấu hình trang
st.set_page_config(page_title="KOC AI Content Generator", layout="wide")
st.title("🚀 KOC AI: Máy Tạo Kịch Bản")

# Nhập liệu ở thanh bên
with st.sidebar:
    st.header("Cài đặt")
    api_key = st.text_input("Dán Google API Key vào đây:", type="password")
    product_name = st.text_input("Tên sản phẩm:")
    product_features = st.text_area("Mô tả sản phẩm/Ưu đãi:")
    submit = st.button("TẠO KỊCH BẢN NGAY", type="primary")

# Xử lý kết quả
if submit:
    if not api_key:
        st.warning("Anh ơi, nhớ nhập API Key ở cột bên trái nhé!")
    else:
        try:
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel('gemini-1.5-flash')
            with st.spinner('AI đang viết bài...'):
                prompt = f"Lập kế hoạch content 5 ngày cho: {product_name}. Đặc điểm: {product_features}. Trình bày dạng bảng rõ ràng."
                response = model.generate_content(prompt)
                st.markdown(response.text)
                st.success("Xong rồi nè anh!")
        except Exception as e:
            st.error(f"Lỗi rồi anh ơi: {e}")
