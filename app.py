import streamlit as st

st.set_page_config(page_title="간단 Vital 체크", page_icon="🚑")

st.title("🚑 간단 Vital Sign 응급도 평가기")
st.write("체온, 심박수(HR), 호흡수(RR)를 입력하면 상태를 자동으로 평가합니다.")

# 입력 섹션
temp = st.number_input("🌡️ 체온 (℃)", min_value=30.0, max_value=45.0, step=0.1)
hr = st.number_input("❤️ 심박수(회/분)", min_value=30, max_value=200, step=1)
rr = st.number_input("🌬️ 호흡수(회/분)", min_value=5, max_value=60, step=1)

if st.button("결과 분석하기 🔍"):
    status_list = []

    # 체온 분석
    if temp < 37.5:
        status_list.append(("정상", "green", "😊 체온은 정상입니다."))
    elif 37.5 <= temp < 38.5:
        status_list.append(("주의", "yellow", "🤒 미열이 있습니다."))
    else:
        status_list.append(("위험", "red", "🔥 고열입니다! 평가가 필요합니다."))

    # 심박수 분석
    if 60 <= hr <= 100:
        status_list.append(("정상", "green", "❤️ 심박수는 정상입니다."))
    elif hr < 60:
        status_list.append(("주의", "yellow", "⚠️ 서맥(느린 맥박)이 있습니다."))
    else:
        status_list.append(("위험", "red", "🚨 빈맥(빠른 맥박)입니다!"))

    # 호흡수 분석
    if 12 <= rr <= 20:
        status_list.append(("정상", "green", "🌬️ 호흡수는 정상입니다."))
    elif rr < 12:
        status_list.append(("주의", "yellow", "⚠️ 저호흡입니다."))
    else:
        status_list.append(("위험", "red", "🚨 빈호흡입니다!"))

    # 전체 종합 위급도 판단
    if any(s[0] == "위험" for s in status_list):
        overall = ("🚨 종합 결과: 위험!", "red")
    elif any(s[0] == "주의" for s in status_list):
        overall = ("⚠️ 종합 결과: 주의 필요", "yellow")
    else:
        overall = ("😊 종합 결과: 정상입니다!", "green")

    # 출력
    st.markdown(f"## <span style='color:{overall[1]}'>{overall[0]}</span>", unsafe_allow_html=True)

    st.write("### 📋 상세 결과")
    for label, color, msg in status_list:
        st.markdown(f"<p style='color:{color}; font-size:18px;'>{msg}</p>", unsafe_allow_html=True)
