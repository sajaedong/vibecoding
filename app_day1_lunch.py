import random

import streamlit as st

st.title("중앙고 오늘의 점심 & 행운 룰렛")
mood = st.radio("오늘 기분은 어때요?", ["피곤함", "보통", "최고"], horizontal=True)
if st.button("오늘의 추천 뽑기!"):
    menu = random.choice(["김치볶음밥", "돈가스", "비빔밥", "떡볶이", "카레라이스"])
    cheer = random.choice(["오늘도 충분히 잘하고 있어요!", "작은 한 걸음이 큰 변화를 만들어요!", "맛있는 점심 먹고 힘내세요!"])
    color = random.choice(["빨강", "파랑", "노랑", "초록", "보라"])
    st.caption(f"오늘 기분: {mood}")
    food_card, cheer_card, color_card = st.columns(3)
    with food_card:
        with st.container():
            st.subheader("🍽️ 오늘의 메뉴")
            st.write(menu)
    with cheer_card:
        with st.container():
            st.subheader("💬 응원 한마디")
            st.write(cheer)
    with color_card:
        with st.container():
            st.subheader("🍀 행운의 색깔")
            st.write(color)
    st.balloons()