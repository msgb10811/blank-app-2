import streamlit as st

# 데이터 정의 (비열 데이터는 기존 코드에 정의되어 있으나 계산식에는 반영되지 않아 유지함)
drinks = ["생수", "탄산음료", "이온음료", "과일주스"]
specific_heats = [4.2, 3.8, 3.9, 4.0]

# 앱 타이틀 및 설명
st.title("🥤 음료 냉각 시간 계산기")
st.write("원하는 음료와 용량을 입력하면 예상 냉각 시간을 계산해 드립니다.")

st.markdown("---")

# 1. 안내 문구 (기존의 print 부분)
st.subheader("📌 프로그램에서 확인 가능한 음료 종류")
st.info(", ".join(drinks))

# 2. 사용자 입력 (기존의 input 부분)
# 텍스트 입력 대신 드롭다운(Selectbox)을 사용하면 오타로 인한 예외 처리가 필요 없어 더 직관적입니다.
user_choice = st.selectbox(
    "냉각 시간을 알고 싶은 음료의 종류를 선택하세요:",
    ["선택하세요"] + drinks
)

# 3. 용량 입력 및 계산 프로세스
if user_choice != "선택하세요":
    # 음료가 선택되었을 때만 용량 입력창이 나타남
    idx = drinks.index(user_choice)
    
    # 숫자 입력 컴포넌트 (기존 int(input()) 대용)
    volume = st.number_input(
        f"{user_choice}의 용량(ml)을 입력하세요:", 
        min_value=0, 
        value=500, 
        step=50
    )
    
    # 계산하기 버튼
    if st.button("냉각 시간 계산하기"):
        if volume > 0:
            # 기존 원본 코드의 계산 공식 유지
            cooling_minutes = volume * 5 * 0.15 / 5
            
            # 결과 출력
            st.success(f"⏳ **{user_choice}** ({volume}ml)의 냉각 시간은 약 **{cooling_minutes:.1f}분** 입니다.")
        else:
            st.warning("용량을 0ml 이상 입력해주세요.")

st.markdown("---")
st.caption("프로그램을 종료하고 싶다면 브라우저 탭을 닫아주시면 됩니다.")
