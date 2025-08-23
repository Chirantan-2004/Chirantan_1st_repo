import streamlit as st
from backend.resume import score_resume, gap_for_role

st.title("📄 Resume Analyzer")
text = st.text_area("Paste your resume text (no PDFs yet).")

col1, col2 = st.columns(2)
with col1:
    role = st.selectbox("Target role", ["data_analyst", "ml_engineer", "backend_engineer", "frontend_engineer"])
with col2:
    analyze = st.button("Analyze")

if analyze:
    if not text.strip():
        st.warning("Paste your resume text first.")
    else:
        scores = score_resume(text)
        st.subheader("Fit Scores (%)")
        st.write(scores)

        have, need = gap_for_role(text, role)
        st.subheader(f"Gap for role: {role}")
        st.markdown("**You have:** " + (', '.join(have) or "—"))
        st.markdown("**You need:** " + (', '.join(need) or "—"))
