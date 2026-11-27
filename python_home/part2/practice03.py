import streamlit as st

st.title("CALCULATOR")
x = st.number_input("숫자 X", min_value=1, max_value=10000, value=1)
y = st.number_input("숫자 Y", min_value=1, max_value=10000, value=1)

if st.button("더하기: +"):
    total = int(x) + int(y)
    st.metric(f"RESULT: {total:,}")

if st.button("빼기: -"):
    total = int(x) - int(y)
    st.metric(f"RESULT: {total:,}")

if st.button("곱하기: *"):
    total = int(x) * int(y)
    st.metric(f"RESULT: {total:,}")

if st.button("나누기: /"):
    total = int(x) / int(y)
    st.metric(f"RESULT: {total:,}")