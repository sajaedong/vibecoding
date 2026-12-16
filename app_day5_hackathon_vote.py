import streamlit as st

st.title("🏆 중앙고 미니 해커톤 인기투표")
st.session_state.setdefault("projects", [])
st.session_state.setdefault("next_project_id", 0)

with st.form("register_project", clear_on_submit=True):
    name = st.text_input("프로젝트 이름")
    creator = st.text_input("제작자")
    submitted = st.form_submit_button("등록")

if submitted:
    if name.strip() and creator.strip():
        st.session_state.projects.append({
            "id": st.session_state.next_project_id,
            "name": name.strip(), "creator": creator.strip(), "votes": 0,
        })
        st.session_state.next_project_id += 1
    else:
        st.warning("프로젝트 이름과 제작자를 모두 입력해 주세요.")

for project in st.session_state.projects:
    info, vote = st.columns([3, 1])
    info.write(f"**{project['name']}** — 제작자: {project['creator']} · {project['votes']}표")
    if vote.button("👍 좋아요 +1", key=f"vote_{project['id']}"):
        project["votes"] += 1

st.subheader("📊 프로젝트별 득표 현황")
if st.session_state.projects:
    st.bar_chart({
        "프로젝트": [p["name"] for p in st.session_state.projects],
        "득표수": [p["votes"] for p in st.session_state.projects],
    }, x="프로젝트", y="득표수")
else:
    st.info("프로젝트를 등록하면 투표 그래프가 표시됩니다.")