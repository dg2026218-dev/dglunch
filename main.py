# main.py
# '두근두근 급식실' 스트림릿 앱 (떨어지는 이모티콘 배경 버전)
# 실행 방법(내 컴퓨터): streamlit run main.py

import random
import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭에 보이는 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱")

# 2. 떨어뜨릴 이모티콘 목록
# 여기에 있는 이모티콘을 바꾸거나 추가하면 떨어지는 그림이 달라져요.
falling_emojis = ["🍙", "🍲", "❤️", "🍚", "🥗", "😋"]

# 3. 떨어지는 이모티콘 개수
emoji_count = 25

# 4. 이모티콘마다 위치, 크기, 속도를 정해서 HTML 만들기
# random.Random(1)처럼 '씨앗(seed)'을 정해 두면 매번 같은 값이 나와요.
# (버튼을 눌러 화면이 새로고침돼도 이모티콘이 갑자기 바뀌지 않게 하려는 거예요.)
rng = random.Random(1)
emoji_html = ""
for i in range(emoji_count):
    emoji = rng.choice(falling_emojis)       # 이모티콘 하나 고르기
    left = rng.randint(0, 100)               # 가로 위치 (0~100%)
    size = rng.randint(20, 45)               # 글자 크기 (px)
    duration = rng.randint(6, 14)            # 떨어지는 데 걸리는 시간 (초)
    delay = rng.randint(0, 10)               # 시작 전 기다리는 시간 (초)
    emoji_html += (
        f"<span class='fall' style='left:{left}%; font-size:{size}px; "
        f"animation-duration:{duration}s; animation-delay:-{delay}s;'>{emoji}</span>"
    )

# 5. CSS로 떨어지는 움직임(애니메이션) 만들기
# @keyframes: 위에서 아래로 내려가며 빙글빙글 도는 움직임을 정의해요.
# animation-delay를 마이너스(-)로 주면 처음부터 화면 곳곳에 이모티콘이 있어요.
css = """
<style>
.stApp {
    background-color: #fff8f0;      /* 연한 크림색 배경 */
}
.fall-box {
    position: fixed;                /* 화면에 고정 */
    top: 0; left: 0;
    width: 100vw; height: 100vh;
    overflow: hidden;
    pointer-events: none;           /* 이모티콘이 버튼 클릭을 방해하지 않게 해요 */
    z-index: 0;
}
.fall {
    position: absolute;
    top: -10vh;
    opacity: 0.6;
    animation-name: fall-down;
    animation-timing-function: linear;
    animation-iteration-count: infinite;   /* 계속 반복 */
}
@keyframes fall-down {
    from { transform: translateY(0) rotate(0deg); }
    to   { transform: translateY(115vh) rotate(360deg); }
}
/* 메뉴 글자와 버튼이 이모티콘 위에 보이도록 해요 */
.block-container {
    position: relative;
    z-index: 1;
}
</style>
"""

# 6. CSS와 이모티콘을 화면에 적용하기 (HTML 사용을 허용해야 해요)
st.markdown(css, unsafe_allow_html=True)
st.markdown(f"<div class='fall-box'>{emoji_html}</div>", unsafe_allow_html=True)

# 7. 앱 제목 표시
st.title("두근두근 급식실")
st.subheader("12월 3일(목) 점심 메뉴")

# 8. 메뉴 목록을 리스트로 만들기
menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치",
]

# 9. 하트 수를 저장할 공간 만들기
# st.session_state는 버튼을 눌러 화면이 새로고침되어도 값을 기억해 주는 저장소예요.
# 처음 실행할 때만 메뉴마다 하트 수를 0으로 만들어 둡니다.
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menus}

# 10. 버튼을 눌렀을 때 실행될 함수
# 해당 메뉴의 하트 수를 1 올립니다.
def add_heart(menu_name):
    st.session_state["hearts"][menu_name] += 1

# 11. 메뉴를 한 줄씩 보여 주고, 옆에 하트 버튼 달기
for menu in menus:
    # 화면을 두 칸으로 나눠요 (왼쪽: 메뉴 이름, 오른쪽: 버튼)
    col1, col2 = st.columns([3, 2])

    # 왼쪽 칸: 메뉴 이름을 글자로 출력
    with col1:
        st.write(f"**{menu}**")

    # 오른쪽 칸: 하트 버튼 (버튼 글자에 현재 하트 수 표시)
    with col2:
        st.button(
            f"❤️ {st.session_state['hearts'][menu]}",
            key=f"btn_{menu}",          # 버튼마다 서로 다른 key가 필요해요
            on_click=add_heart,         # 클릭하면 add_heart 함수 실행
            args=(menu,),               # 함수에 메뉴 이름을 전달
        )
