# -*- coding: utf-8 -*-
import streamlit as st
import requests
import datetime
import pytz
import re
import wikipedia

# 위키백과 언어 설정
wikipedia.set_lang("ko")

st.title("🍽️ 상암고 오늘의 급식 & 음식 설명")

# 오늘 날짜
한국시간 = pytz.timezone("Asia/Seoul")
현재 = str(datetime.datetime.now(한국시간))
오늘 = 현재[2:4] + 현재[5:7] + 현재[8:10]

# 급식 API 호출
url = f"https://open.neis.go.kr/hub/mealServiceDietInfo?ATPT_OFCDC_SC_CODE=B10&SD_SCHUL_CODE=7010806&Type=json&MLSV_YMD={오늘}"
try:
    data = requests.get(url).json()
    target = data['mealServiceDietInfo'][1]['row']
    dish_str = target[0]["DDISH_NM"]
except:
    st.warning("오늘 급식 정보를 가져오지 못했습니다.")
    dish_str = ""

# 메뉴 정리
클린1 = dish_str.replace("<br/>", "\n")
클린2 = re.sub(r"wd", "", 클린1)
클린3 = re.sub(r"\s?\d+", "", 클린2)
최종3 = 클린3.replace("(", "").replace(")", "").replace(".", "")
오늘급식 = [menu.strip() for menu in 최종3.split("\n") if menu.strip()]

# 음식 기본 설명
food_info = {
    "현미밥": "현미를 그대로 지은 밥으로, 백미보다 섬유질과 비타민이 풍부합니다.",
    "된장찌개": "한국의 전통 발효식품 된장으로 끓인 찌개. 삼국시대부터 먹어온 대표적인 한식.",
    "돈육김치볶음": "돼지고기와 김치를 함께 볶아낸 한국 가정식 요리. 고소하고 칼칼한 맛이 특징."
}

# 음식 설명 가져오기 함수
def get_food_info(menu):
    if menu in food_info:
        return food_info[menu]
    try:
        return wikipedia.summary(menu, sentences=2)
    except:
        return "👉 설명을 찾을 수 없습니다."

# 오늘 급식 표시
if 오늘급식:
    st.subheader(f"📅 오늘({오늘}) 상암고 급식")
    for menu in 오늘급식:
        st.write(f"🍽️ **{menu}** → {get_food_info(menu)}")
else:
    st.warning("오늘은 급식 정보가 없습니다.")

# ---------------------------
# 검색 기능 (새로고침 없이)
# ---------------------------
st.subheader("🔍 궁금한 음식 검색")

# form 사용 → 엔터나 버튼 클릭 시 결과만 아래에 나타남
with st.form(key='food_search_form'):
    query = st.text_input("음식 이름을 입력하세요")
    submit_button = st.form_submit_button("검색")
    if submit_button and query.strip():
        query_clean = query.strip()
        설명 = get_food_info(query_clean)
        st.success(f"🍽️ {query_clean} → {설명}")

