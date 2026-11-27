import streamlit as st

st.set_page_config(page_title="상품 소개", layout="wide")
st.title("카페")
st.markdown("**원두** 좋은거 씀")
st.sidebar.write("에스프레소 + 물")
st.sidebar.write("에스프레소 + 우유")
left, right = st.columns(2)
with left:
    st.header("아메리카노")
    st.write("에스프레소 + 물")
    st.header("카페라떼")
    st.write("에스프레소 + 우유")
with right:
    st.header("**P R I C E**")
    st.write("아메리카노: 2000원")
    st.write("")
    st.write("")
    st.write("")
    st.write("")
    st.write("카페라떼: 3000원")