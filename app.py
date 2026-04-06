import streamlit as st

# 화면 넓이 설정
st.set_page_config(layout="centered")

st.title("모임 회비 관리 계산기")
st.caption("총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.")

# 계산 결과를 저장할 session_state 초기화
if "per_person" not in st.session_state:
    st.session_state.per_person = 27500
if "total_with_tip" not in st.session_state:
    st.session_state.total_with_tip = 110000

col1, col2 = st.columns(2)

with col1:
    total_amount = st.number_input("총 금액 (원)", value=100000, step=1000)
    people_count = st.number_input("인원 수 (명)", value=4, step=1, min_value=1)
    tip_percentage = st.slider("팁/서비스 비율 (%)", 0, 20, 10)

with col2:
    st.text_input("1인당 금액 (원)", value=st.session_state.per_person, disabled=True)
    st.text_input("팁 포함 총 금액 (원)", value=st.session_state.total_with_tip, disabled=True)

col3, col4 = st.columns(2)

with col3:
    if st.button("Clear", use_container_width=True):
        st.session_state.per_person = ""
        st.session_state.total_with_tip = ""
        st.rerun()

with col4:
    # Submit 버튼 (주황색 강조)
    if st.button("Submit", type="primary", use_container_width=True):
        total_tip_calculated = int(total_amount * (1 + tip_percentage / 100))
        per_person_calculated = int(total_tip_calculated / people_count)
        st.session_state.total_with_tip = total_tip_calculated
        st.session_state.per_person = per_person_calculated
        st.rerun()