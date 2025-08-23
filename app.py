import streamlit as st

st.set_page_config(page_title="AI Career Guide", page_icon="🎯", layout="wide")

st.title("🎯 AI Career Guide")
st.markdown(
    '''
Welcome to **AI Career Guide** — a multi-tool assistant for students and professionals.
Use the sidebar to open features like the **Gemini Chatbot**, **Resume Analyzer**, **Skill Gap Analyzer**, **Mock Interview**, and more.

**Tip:** Add your API keys in `Settings → Secrets` on Streamlit Cloud to enable LLM-powered features.
- `OPENAI_API_KEY` for OpenAI
- `GOOGLE_API_KEY` for Google Generative AI (Gemini)

''')

st.info("This is the Home page. Open a tool from the sidebar (the 'pages' items).")
