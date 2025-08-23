import streamlit as st

st.title("🧩 Personality Quiz (Toy)")
q1 = st.radio("You prefer:", ["Data", "Design"])
q2 = st.radio("You enjoy:", ["People-facing work", "Deep focus"])
if st.button("Result"):
    if q1 == "Data" and q2 == "Deep focus":
        st.success("Roles to explore: Data Analyst, ML Engineer")
    elif q1 == "Design":
        st.info("Roles to explore: Frontend Engineer, UX Analyst")
    else:
        st.write("Consider roles blending collaboration and analysis, like Product Analyst.")
