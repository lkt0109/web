# 정상 csv와 오류 csv를 각각 준비하고 어떤 메시지가 나타나야 하는지 기록하세요.
# 사용자에게 필수 열을 안내 하는 설명을 추가합니다.

import streamlit as st
from common import parse_sales

st.title("CSV 업로드")
uploaded = st.file_uploader("매출 CSV", type=["csv"])
if uploaded is None:
    st.info("data/sales.csv를 선택하세요.")
else:
    try:
        rows = parse_sales(uploaded.getvalue())
        st.dataframe(rows)
        st.success(f"{len(rows)}행을 읽었습니다.")
    except ValueError as exc:
        st.error(str(exc))