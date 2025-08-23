import streamlit as st
from backend.emailer import write_email

st.title("✉️ Email Writer")
purpose = st.text_input("Purpose", "job application for Data Analyst")
to_name = st.text_input("To", "Hiring Manager")
from_name = st.text_input("Your name", "Chirantan")
if st.button("Generate Email"):
    st.code(write_email(purpose, to_name, from_name))
