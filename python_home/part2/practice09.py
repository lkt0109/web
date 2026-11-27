import streamlit as st

st.title("계산 결과 재사용")
# @st.cache_data(ttl=5)
def sum_squares(limit):
    result = 0
    for i in range(limit+1):
        result += i
    return result

limit = st.number_input("끝 숫자", min_value=1, max_value=1000000000000000, value=3)
with st.spinner("계산 중"):
    result = sum_squares(int(limit))
st.metric("합", result)
if st.button("이 함수 캐시 지우기"):
    sum_squares.clear()
    st.success("캐시를 지웠습니다.")