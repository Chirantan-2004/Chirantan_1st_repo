import streamlit as st
from backend.llm import complete

st.title("🤖 Gemini / OpenAI Chatbot")
prompt = st.text_area("Ask anything about careers, skills, jobs, etc.")
if st.button("Ask"):
    if prompt.strip():
        with st.spinner("Thinking..."):
            st.write(complete(prompt))
    else:
        st.warning("Please enter a prompt.")
