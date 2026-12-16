import secrets

import streamlit as st

st.set_page_config(page_title="오늘의 행운 | 랜덤 추첨", page_icon="✳", layout="wide")
st.title("✳ 오늘의 행운")
st.caption("고민은 잠시 내려놓고, 행운에 맡겨보세요.")

with st.sidebar:
    st.header("✦ 추첨 설정")
    count = st.number_input("참가 인원", min_value=2, max_value=20, value=6, step=1)
    mode = st.radio("추첨 방식", ["룰렛 돌리기", "사다리타기"])
    st.caption("2명부터 20명까지 참여할 수 있어요.")

st.subheader("행운의 룰렛" if mode == "룰렛 돌리기" else "두근두근 사다리")
st.write(f"참가자 {count}명")
st.write("버튼을 눌러 룰렛을 돌려보세요." if mode == "룰렛 돌리기" else "사다리를 따라 행운의 주인공을 찾아요.")

if st.button("룰렛 돌리기" if mode == "룰렛 돌리기" else "사다리 타기", type="primary"):
    start = secrets.randbelow(count)
    route = [start]
    if mode == "사다리타기":
        position = start
        for _ in range(8):
            lane = 0
            while lane < count - 1:
                if secrets.randbelow(3) == 0:
                    if position == lane:
                        position += 1
                    elif position == lane + 1:
                        position -= 1
                    lane += 2
                else:
                    lane += 1
            route.append(position)
    st.session_state.draw_result = route[-1]
    st.session_state.draw_mode = mode
    st.session_state.draw_count = count
    st.session_state.draw_route = route
    st.balloons()

if st.session_state.get("draw_count") == count and st.session_state.get("draw_mode") == mode:
    winner = st.session_state.draw_result
    st.success(f"오늘의 행운은 {winner + 1}번 참가자!")
    if mode == "사다리타기":
        path = " → ".join(f"{lane + 1}번" for lane in st.session_state.draw_route)
        st.caption(f"사다리 경로: {path}")
    columns = st.columns(min(count, 5))
    for participant in range(count):
        columns[participant % len(columns)].write(
            f"🎉 **{participant + 1}번**" if participant == winner else f"참가자 {participant + 1}"
        )
else:
    st.info("두근두근, 행운의 주인공을 기다리는 중")

st.divider()
st.caption("LUCKY DRAW · 모두에게 공평한 한 번의 기회")
