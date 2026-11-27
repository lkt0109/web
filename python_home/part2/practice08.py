import streamlit as st

st.title("대화 이력 연습 EX")
if "messages" not in st.session_state:
    st.session_state.messages = []
if st.button("대화 지우기"):
    st.session_state.messages = []

question = st.chat_input("질문")
count = len(str(question))
if question:
    st.session_state.messages.append({
        "role": "user", "content": question, "bot": count
    })

if len(st.session_state.messages) < 10:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])
            st.write(message["bot"])
else:
    for message in st.session_state.messages[-10::]:
            with st.chat_message(message["role"]):
                st.write(message["content"])
                st.write(message["bot"])