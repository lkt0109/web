from pathlib import Path
import streamlit as st
from common import parse_sales, summarize

st.set_page_config(page_title="파이썬 시험", layout="wide")
st.title("common.py")
st.subheader("""1. 입력 문자열의 앞뒤 공백(strip())을 제거하고 정수 변환 및 허용 범위를 검사하며, 잘못된 값("abc", "ㅗ", 범위 이탈 등)에 대해 한글 메시지가 담긴 ValueError를 발생시키는 검증 함수를 작성하세요.""")
raw = st.text_input("4자리 이하 정수 입력하세요")
try:
    value = int(raw.strip())
    if value > 9999:
        raise ValueError(st.error("4자리까지만 가능"))
    st.write(value, "DONE!")
except ValueError:
    st.error("정수를 입력하세요. 4자리까지만")

# ==========================================================================================

st.subheader("""2. quote(price, quantity, shipping=3000)와 sum_values(*args) 함수를 구현하고, print()만 하는 함수와 return으로 값을 반환하는 함수의 차이를 설명하세요.""")

def quote(price, quantity, shipping=3000):
    subtotal = price * quantity
    return sum_values(subtotal, shipping)

def sum_values(*args):
    return sum(args)

with st.form("2-2_form"):
    p = st.number_input("가격", max_value=100000, min_value=0, value=0)
    q = st.number_input("개수", max_value=100, min_value=0, value=0)
    submitted = st.form_submit_button("입력 완료")

if submitted:
    st.success(f"배송비 무료: {quote(p, q, shipping=0)}")
    st.success(f"배송비 포함: {quote(p, q)}")

st.write("print()는 ()안의 값을 콘솔에 출력해주는 함수이고, return으로 값을 반환하는 함수는 인수가 매개변수로써 함수로 전달 되어(매개변수가 없을 수도 있음) 함수속에서 처리가 된 값을 다시 반환해준다")

# ==========================================================================================

st.subheader("""3. parse_sales(raw)와 summarize(rows)를 구현해 CSV 바이트 검증(utf-8-sig, 크기 제한, 필수 열 ['product', 'quantity', 'price'], 행별 범위 검사)과 집계(revenue, quantity,by_product)를 처리하세요.""")

uploaded = st.file_uploader("UTF-8 CSV", type=["csv"])
sample = Path(__file__).resolve().parents[0] / "data" / "sales.csv"
raw = uploaded.getvalue() if uploaded else sample.read_bytes()

try:
    rows = parse_sales(raw)
except ValueError as exc:
    st.error(str(exc))
    st.stop()
choices = ["전체"] + sorted({row["product"] for row in rows})
selected = st.selectbox("상품", choices)
filtered = rows if selected == "전체" else [
    row for row in rows if row["product"] == selected
]
summary = summarize(filtered)
st.metric("총매출", f"{summary["revenue"]:,}원")
st.metric("수량", summary["quantity"])
st.dataframe(filtered)
if filtered:
    st.bar_chart(summary["by_product"])
else:
    st.info("표시할 데이터가 없습니다.")