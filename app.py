import streamlit as st

st.title("🏆 중앙고 미니 해커톤 실시간 투표 보드")
st.caption("득표는 현재 브라우저 세션에서만 유지됩니다.")

if "projects" not in st.session_state:
    st.session_state.projects = {
        "영단어 플래시카드": 2,
        "급식 평점 보드": 3,
        "포모도로 집중 타이머": 1,
    }

with st.form("add_form", clear_on_submit=True):
    new_name = st.text_input("새 프로젝트 이름 등록")
    if st.form_submit_button("➕ 등록") and new_name.strip():
        st.session_state.projects.setdefault(new_name.strip(), 0)

for name, votes in st.session_state.projects.items():
    c1, c2 = st.columns([3, 1])
    c1.write(f"**{name}** — {votes}표")
    if c2.button("👍 좋아요", key=f"vote_{name}"):
        st.session_state.projects[name] += 1
        st.rerun()

st.subheader("📊 실시간 득표 현황")
st.bar_chart(st.session_state.projects)
