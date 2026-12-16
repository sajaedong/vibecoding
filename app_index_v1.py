import streamlit as st

st.set_page_config(page_title="중앙고 진로·탐구 포트폴리오", page_icon="🎓", layout="wide")
st.title("🎓 [홍길동]의 진로·탐구 포트폴리오")
st.caption("중앙고등학교 바이브코딩 시작! · 데이터와 코딩으로 사회 문제를 해결하는 예비 공학도")

stats = [("4건", "수행 프로젝트 (예시)"), ("6편", "심화 탐구 보고서 (예시)"), ("12권", "진로 연계 독서 (예시)")]
for column, (number, label) in zip(st.columns(3), stats):
    column.metric(label, number)
st.caption("표시된 통계와 사례는 포트폴리오의 예시 데이터입니다.")

tabs = st.tabs(["소개·교과", "프로젝트", "활동·로드맵", "독서 탐구"])

with tabs[0]:
    st.header("나의 진로 비전 & 지원 동기")
    left, right = st.columns(2)
    with left:
        st.markdown("희망 전공은 소프트웨어학과입니다.")
        st.markdown("관심 키워드는 데이터 분석과 문제 해결입니다.")
        st.markdown("데이터와 코딩으로 사회 문제를 이해하고, 실용적인 해결책을 만드는 공학도를 목표로 합니다.")
    with right:
        st.subheader("진로 요약")
        st.write("**희망 계열:** 예시 — 공학 계열")
        st.write("**핵심 관심사:** 예시 — 사회 문제 해결")
        st.write("**대표 기술:** 예시 — 데이터 분석·코딩")
        st.markdown("`#문제해결` `#데이터분석` `#협업`")
    st.divider()
    st.header("교과 세특 연계 역량")
    subjects = [
        ("정보·프로그래밍", "예시 — 데이터를 정리하고 간단한 프로그램으로 문제 해결 과정을 구현합니다."),
        ("확률과 통계", "예시 — 자료를 분석해 확률적 근거를 바탕으로 해석하고 결과를 제시합니다."),
        ("과학 탐구 실험", "예시 — 가설을 세우고 실험 데이터를 기록·비교하여 탐구 결론을 도출합니다."),
    ]
    for column, (title, description) in zip(st.columns(3), subjects):
        column.subheader(title)
        column.write(description)

projects = [
    {"category": "웹·코딩", "icon": "💻", "title": "예시 프로젝트 1",
     "summary": "예시 — 탐구 질문과 데이터 분석 과정을 간단히 정리한 프로젝트입니다.",
     "tools": ["HTML", "CSS", "JS"],
     "motive": "예시 — 탐구 질문을 쉽게 정리하고 결과를 한눈에 보여줄 필요를 느꼈습니다.",
     "process": "예시 — 화면 구조를 나누고 반응형 스타일과 다크모드 전환을 단계별로 적용했습니다.",
     "reflection": "예시 — 사용자에게 필요한 정보를 간결하게 전달하는 화면 설계의 중요성을 배웠습니다."},
    {"category": "교과탐구", "icon": "🔬", "title": "예시 프로젝트 2",
     "summary": "예시 — 코딩으로 문제 해결 절차를 구현한 바이브코딩 프로젝트입니다.",
     "tools": ["HTML", "JS"],
     "motive": "예시 — 코딩으로 문제 해결 절차를 직접 확인해 보고 싶었습니다.",
     "process": "예시 — 입력값을 처리하고 결과를 표시하는 작은 프로그램을 순서대로 구현했습니다.",
     "reflection": "예시 — 문제를 작은 단계로 나누면 오류를 찾고 개선하기 쉬워진다는 점을 느꼈습니다."},
    {"category": "동아리", "icon": "📊", "title": "예시 프로젝트 3",
     "summary": "예시 — 조사 결과를 시각적으로 표현하고 개선점을 제안한 탐구입니다.",
     "tools": ["HTML", "JS"],
     "motive": "예시 — 조사 결과를 보기 쉽게 정리하고 개선점을 제안하고 싶었습니다.",
     "process": "예시 — 자료를 표와 그래프 형태로 구성하고 의미를 비교해 개선 방향을 정리했습니다.",
     "reflection": "예시 — 데이터의 표현 방식에 따라 전달되는 내용이 달라질 수 있다는 점을 배웠습니다."},
    {"category": "웹·코딩", "icon": "🤖", "title": "예시 — Ollama 학습 도우미",
     "summary": "Ollama를 활용해 예시 질문에 답하는 대화형 화면을 구성합니다.",
     "tools": ["Ollama", "HTML", "JS"],
     "motive": "예시 — 학습 질문을 입력하면 예시 답변을 확인할 수 있는 화면을 만들어 보고 싶었습니다.",
     "process": "예시 — 질문 입력과 답변 표시 흐름을 구성하고 대화형 화면의 기본 동작을 구현했습니다.",
     "reflection": "예시 — 대화형 도구를 사용할 때 입력 내용과 결과를 명확히 구분하는 것이 중요하다고 느꼈습니다."},
]

with tabs[1]:
    st.header("대표 탐구 & 바이브코딩 프로젝트")
    category = st.radio("프로젝트 분류", ["전체", "웹·코딩", "교과탐구", "동아리"], horizontal=True)
    visible_projects = [p for p in projects if category == "전체" or p["category"] == category]
    for start in range(0, len(visible_projects), 2):
        columns = st.columns(2)
        for column, project in zip(columns, visible_projects[start:start + 2]):
            with column:
                with st.container():
                    st.caption(f"{project['icon']} {project['category']} · {', '.join(project['tools'])}")
                    st.subheader(project["title"])
                    st.write(project["summary"])
                    with st.expander("자세히 보기"):
                        st.write("**탐구 동기**", project["motive"])
                        st.write("**해결 과정**", project["process"])
                        st.write("**느낀 점**", project["reflection"])

with tabs[2]:
    st.header("수상 및 주요 활동 기록")
    activities = [
        {"시기": "2024 1학기", "활동명": "예시 — 교내 탐구 발표", "구분": "교내 활동", "역할 및 성과": "예시 — 발표 자료 정리 및 팀 내 역할 수행"},
        {"시기": "2024 2학기", "활동명": "예시 — 코딩 동아리 프로젝트", "구분": "동아리", "역할 및 성과": "예시 — 화면 구현 담당 및 결과 공유"},
        {"시기": "2025 1학기", "활동명": "예시 — 진로 연계 독서 탐구", "구분": "독서·탐구", "역할 및 성과": "예시 — 핵심 내용 요약 및 진로 연결"},
        {"시기": "2025 2학기", "활동명": "예시 — 학습 콘텐츠 제작", "구분": "교내 활동", "역할 및 성과": "예시 — 콘텐츠 기획 및 피드백 반영"},
    ]
    query = st.text_input("활동 기록 검색")
    filtered = [row for row in activities if query.casefold() in " ".join(row.values()).casefold()]
    if filtered:
        st.dataframe(filtered, use_container_width=True, hide_index=True)
    else:
        st.info("일치하는 활동 기록이 없습니다.")
    st.subheader("학교 활동 4줄 요약 — 예시")
    st.caption("아래 문장은 구조 예시입니다. 실제 활동의 사실과 수치로 바꿔 주세요.")
    for label, text in [
        ("동기", "예시 — 급식 잔반을 줄이는 캠페인의 효과를 확인하고 싶은 문제의식에서 출발했습니다."),
        ("과정", "예시 — 잔반 기록을 기간별로 정리하고 메뉴·시간대별 차이를 비교하며 원인 가설을 세웠습니다."),
        ("결과", "예시 — 분석 결과를 표와 그래프로 정리해 개선 아이디어를 제안하고 팀과 공유했습니다."),
        ("배운점", "예시 — 데이터의 기준과 한계를 밝히고 분석 결과를 구체적인 개선 행동과 연결하는 법을 배웠습니다."),
    ]:
        st.write(f"**{label}:** {text}")
    st.divider()
    st.header("고교 3년 진로 성장 로드맵")
    st.write("**1학년 · 기초 탐색 — 관심 분야와 학습 습관 탐색**")
    st.write("예시 — 여러 교과와 활동을 경험하며 관심 주제를 기록하고, 기본적인 탐구·코딩 습관을 만들어 갑니다.")
    st.write("**2학년 · 심화 탐구 — 관심 주제를 깊이 탐구**")
    st.write("예시 — 선택한 주제의 탐구 질문을 세우고 자료 분석이나 프로젝트를 통해 근거와 결과를 정리합니다.")
    st.write("**3학년 · 전공 연결 — 진로와 전공을 구체적으로 연결**")
    st.write("예시 — 탐구 결과와 경험을 바탕으로 희망 전공의 핵심 역량을 확인하고 진로 목표를 구체화합니다.")

with tabs[3]:
    st.header("진로 연계 독서 탐구 기록")
    books = [
        ("예시 도서명 — 생각에 관한 생각", "저자: 예시 — 다니엘 카너먼",
         "예시 인용구 — 빠른 직관과 느린 판단이 함께 작동한다는 점을 떠올리게 합니다.",
         "내 진로와의 연결점: 예시 — 데이터 해석에서 직관과 논리적 검증을 함께 사용하려 합니다."),
        ("예시 도서명 — 사피엔스", "저자: 예시 — 유발 하라리",
         "예시 인용구 — 큰 변화는 사람들의 공동 신념과 연결된다는 점을 생각하게 합니다.",
         "내 진로와의 연결점: 예시 — 기술 개발이 사회와 사람에게 미치는 영향을 함께 살피려 합니다."),
        ("예시 도서명 — 디자인 씽킹", "저자: 예시 — 팀 브라운",
         "예시 인용구 — 사람의 필요를 이해한 뒤 여러 가능성을 실험하는 과정이 중요합니다.",
         "내 진로와의 연결점: 예시 — 공학 문제를 해결할 때 사용자 관점과 시제품 실험을 활용하려 합니다."),
    ]
    st.caption("예시 — 읽은 책의 핵심 인용구와 진로 관심사를 연결해 기록합니다.")
    for column, book in zip(st.columns(3), books):
        with column:
            with st.container():
                st.subheader(book[0])
                st.caption(book[1])
                st.info(book[2])
                st.write(book[3])

st.divider()
st.caption("중앙고등학교 | [이름] 진학 포트폴리오")
st.markdown("[이메일 보내기](mailto:example@example.com)")
