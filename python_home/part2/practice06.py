import streamlit as st

st.title("점수 카운터")
if "count" not in st.session_state:
    st.session_state.count = 0
if st.button("증가"):
    st.session_state.count += 10
if st.button("감소"):
    if st.session_state.count < 3:
        st.error("점수가 0 미만이 되어선 안됩니다.")
        st.session_state.count = 0
    else:
        st.session_state.count -= 3
if st.button("초기화"):
    st.session_state.count = 0
st.metric("현재 값", st.session_state.count)