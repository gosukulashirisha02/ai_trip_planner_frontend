import streamlit as st
import requests



S_URL=st.secrets["S_URL"].rstrip("/")

w_tab,web_tab,b_tab=st.tabs([
    "weather_tool","web_search_tool","Budget_Calculator_tool "
])

with w_tab:
    st.title("🌦 AI Weather Agent")
    city=st.text_input("enter city")
    question=st.text_input("ask weather question",)
    if st.button("Ask Agent"):
        res=requests.post(f"{S_URL}/tool_calling",params={
            "city":city,
            "question":question
        })
        st.success(res.json()["messages"][-1]["content"])
with web_tab:
    st.title("AI web search agent")
    question=st.text_input(
        "ask genaral question",
        key="web_question"
    )
    if st.button("search web"):
        res=requests.post(f"{S_URL}/web_tool_calling",params={
            "question":question
        })
        if res.status_code == 200:
            result = res.json()
            st.success(
                result["messages"][-1]["content"]
    )
        else:
            st.error(f"Error: {res.status_code}")
            st.text(res.text)
with b_tab:
    st.title("AI Budget Calculator")
    destination=st.text_input(
        "destination",
        key="budget_destination"
    )
    days=st.number_input(
        "number of days",
        min_value=1,
        value=5
    )
    if st.button("Calculate Budget"):
        res=requests.post(f"{S_URL}/budget_tool_calling",params={
            "destination":destination,
            "days":days
        })
        result = res.json()
        st.success(
            result["messages"][-1]["content"]
        )