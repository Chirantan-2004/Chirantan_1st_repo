import streamlit as st

st.title("🎯 Career Goal Planner")
goal = st.text_input("Target goal", "Become a Data Analyst in 6 months")
st.subheader("30-Day Plan (Template)")
if st.button("Create Plan"):
    weeks = [
        "Week 1: Fundamentals (Python, SQL) — 7 hrs",
        "Week 2: Data wrangling with Pandas — 7 hrs",
        "Week 3: Exploratory Data Analysis + Excel — 7 hrs",
        "Week 4: Tableau dashboards + mini-project — 7 hrs",
    ]
    for w in weeks:
        st.markdown(f"- {w}")
