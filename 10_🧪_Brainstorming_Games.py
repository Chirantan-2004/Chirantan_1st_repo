import streamlit as st
from backend.tools import brainstorm_prompts

st.title("🧪 Brainstorming Games")
seed = st.text_input("Seed concept", "Campus placements")
if st.button("Generate Prompts"):
    for p in brainstorm_prompts(seed):
        st.markdown(f"- {p}")
