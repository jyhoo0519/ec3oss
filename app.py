import streamlit as st

st.title("오픈소스소프트웨어실습 - 실습 3")
st.write("EC2 배포 및 터미널 로그 테스트 화면입니다.")

user_input = st.text_input("아무 텍스트나 입력해 보세요:")

if st.button("실행 확인"):
    st.success(f"입력하신 내용: {user_input}")
    print(f"=========================================")
    print(f">>> [로그] 앱 정상 작동 중! 입력값: {user_input} <<<")
    print(f"=========================================")
