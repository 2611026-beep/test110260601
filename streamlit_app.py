import streamlit as st

# 1. 페이지 설정
st.set_page_config(
    page_title="나의 멋진 자기소개",
    page_icon="👋",
    layout="centered"
)

# 2. 제목 및 헤더
st.title("👋 안녕하세요! 저를 소개합니다")
st.markdown("---")

# 3. 사이드바 - 정보 입력창
st.sidebar.header("📝 정보 입력하기")
name = st.sidebar.text_input("이름", "87세할머니의끌어치기")
role = st.sidebar.text_input("직무 / 역할", "노인정 넘버원 퀸카 ( 홍삼 캔디 99999개 보유)")
motto = st.sidebar.text_input("좌우명", "어장크기 ㄴ럽혀가는 바쁜 할배들 서울에서 대전대구 전국허세들 다 모여주세요 연양갱주세요")

# 기술 스택 선택 (멀티셀렉트)
skills = st.sidebar.multiselect(
    "보유 기술 스택",
    ["Python", "Streamlit", "Data Analysis", "Machine Learning", "HTML/CSS", "SQL"],
    default=["Python", "Streamlit"]
)

# 간단한 소개글
bio = st.sidebar.text_area(
    "자기소개 한 줄", 
    "데이터와 웹 개발에 관심이 많은 열정적인 개발자입니다. 항상 새로운 기술을 배우는 것을 즐깁니다."
)

# 4. 메인 화면 - 자기소개서 출력
col1, col2 = st.columns([1, 2])

with col1:
    # 프로필 이미지 대체 (스트림릿 기본 이모지 활용)
    st.markdown("<h1 style='text-align: center; font-size: 100px;'>🧑‍💻</h1>", unsafe_allow_html=True)

with col2:
    st.subheader(f"안녕하세요, **{name}**입니다!")
    st.caption(f"🚀 {role}")
    st.write(f"💬 *\"{motto}\"*")

st.markdown("---")

### 5. 상세 소개 섹션
st.subheader("📌 자기소개")
st.write(bio)

# 기술 스택을 태그 형태로 보여주기
st.subheader("🛠️ Skills")
if skills:
    # 예쁘게 배치하기 위해 가로로 나열
    cols = st.columns(len(skills))
    for i, skill in enumerate(skills):
        cols[i].info(f"**{skill}**")
else:
    st.write("선택된 기술 스택이 없습니다.")

st.markdown("---")

# 6. 연락처 및 링크 (소셜 미디어 등)
st.subheader("📫 Contact & Links")
c1, c2, c3 = st.columns(3)
with c1:
    st.link_button("📂 GitHub", "https://github.com")
with c2:
    st.link_button("📝 Blog", "https://velog.io")
with c3:
    st.link_button("📧 Email", "mailto:your_email@example.com")

# 축하 효과 (옵션 - 방문자가 좋아해요!)
if st.button("🎉 환영해 주기"):
    st.balloons()
    st.success(f"{name}님의 페이지에 오신 것을 환영합니다!")
