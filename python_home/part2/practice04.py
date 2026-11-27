import pandas as pd
import streamlit as st

st.title("성적 계산기")
subject_score = [
    {"이름": "AAA", "국어": 33, "수학": 33, "영어": 49},
    {"이름": "BBB", "국어": 73, "수학": 39, "영어": 87},
    {"이름": "CCC", "국어": 93, "수학": 50, "영어": 98},
]
df = pd.DataFrame(subject_score)
df["avg_score"] = (df["국어"] + df["수학"] + df["영어"]) / 3
st.dataframe(df, hide_index=True)
st.bar_chart(df.set_index("이름")["avg_score"])
