import streamlit as st
from backend.skills import compare

st.title("📊 Skill Gap Analyzer")
role = st.selectbox("Target role", ["Data Analyst", "ML Engineer", "Backend Engineer"])
skills = st.text_input("Your skills (comma-separated)", "Python, SQL, Pandas")
if st.button("Compare"):
    user = [s.strip() for s in skills.split(",") if s.strip()]
    result = compare(user, role)
    st.markdown("**You have:** " + (", ".join(result['have']) or "—"))
    st.markdown("**You need:** " + (", ".join(result['need']) or "—"))
