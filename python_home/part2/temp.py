import random
import time
import pandas as pd
import streamlit as st

# 페이지 기본 설정
st.set_page_config(
    page_title="행운의 로또 추첨기", page_icon="🎰", layout="centered"
)

st.title("🎰 파이썬 Streamlit 로또 추첨기")
st.caption("버튼을 눌러 오늘의 행운 번호를 뽑아보세요!")

# 세션 상태 초기화 (이전 당첨 내역 저장용)
if "history" not in st.session_state:
  st.session_state.history = []

tab1, tab2 = st.tabs(["🎲 번호 추첨하기", "📊 당첨 통계 확인"])

with tab1:
  st.subheader("오늘의 행운 번호")

  # 추첨 방식 선택
  num_games = st.slider("몇 게임을 추첨할까요?", 1, 5, 1)

  if st.button("🔥 번호 추첨 시작!", type="primary"):
    with st.spinner("행운의 공을 굴리는 중입니다..."):
      time.sleep(0.5)  # 애니메이션 효과 연출

    for i in range(num_games):
      # 1~45 중 6개 무작위 추출 후 정렬
      numbers = sorted(random.sample(range(1, 46), 6))
      bonus = random.choice([n for n in range(1, 46) if n not in numbers])

      # 결과 기록 저장
      st.session_state.history.append({
          "게임": len(st.session_state.history) + 1,
          "번호": ", ".join(map(str, numbers)),
          "보너스": bonus,
      })

      # 화면 출력
      st.success(f"**{i+1}번째 게임:** {numbers} (보너스: {bonus})")

    st.balloons()  # 축하 풍선 효과

with tab2:
  st.subheader("📜 지금까지 추첨한 번호 기록")

  if st.session_state.history:
    df = pd.DataFrame(st.session_state.history)
    st.dataframe(df, use_container_width=True)

    if st.button("기록 초기화"):
      st.session_state.history = []
      st.rerun()
  else:
    st.info("아직 추첨한 번호가 없습니다. 첫 번째 탭에서 번호를 뽑아보세요!")

st.divider()

# 재미 요소: 간단한 1등 가상 시뮬레이션
with st.expander("💡 재미로 보는 1등 가상 시뮬레이터"):
  st.write("1등이 될 때까지 얼마나 걸릴지 번호를 돌려봅니다.")
  my_num = sorted(random.sample(range(1, 46), 6))
  st.write(f"내 고정 번호: **{my_num}**")

  if st.button("10,000회 연속 구매 시뮬레이션"):
    count = 0
    match_3 = 0  # 5등
    match_4 = 0  # 4등
    match_5 = 0  # 3등

    for _ in range(10000):
      count += 1
      draw = set(random.sample(range(1, 46), 6))
      matched = len(set(my_num) & draw)

      if matched == 3:
        match_3 += 1
      elif matched == 4:
        match_4 += 1
      elif matched == 5:
        match_5 += 1

    st.warning(f"1,000만 원(10,000장)을 썼을 때 결과:")
    col1, col2, col3 = st.columns(3)
    col1.metric("5등 (5천원)", f"{match_3}회")
    col2.metric("4등 (5만원)", f"{match_4}회")
    col3.metric("3등 (150만원)", f"{match_5}회")
    st.caption("※ 1등/2등은 1만 번 돌려도 안 나올 확률이 훨씬 큽니다!")