import streamlit as st

st.title("참가 인원 신청서")
with st.form("peoples"):
    email = st.text_input("이메일")
    number = st.text_input("참가 인원 수", value="1")
    submitted = st.form_submit_button("확인")

if submitted:
    st.session_state.pop("result_num", None)
    st.session_state.pop("result_email", None)
    try:
        people = int(number)
        if not 1 <= people <= 10:
            raise ValueError("1~10을 입력하세요.")
        st.session_state.result_num = people
        if "@" not in email:
            raise ValueError("이메일을 입력하세요")
        st.session_state.result_email = email
    except ValueError:
        st.error("인원 수는 1~10와 이메일을 입력하세요.")
if "result_num" in st.session_state and "result_email" in st.session_state:
    st.metric("인원수", st.session_state.result_num )
    st.metric("email", st.session_state.result_email )

    
