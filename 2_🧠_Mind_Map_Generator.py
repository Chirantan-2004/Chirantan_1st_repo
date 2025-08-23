import streamlit as st
from backend.tools import mind_map_bullets

st.title("🧠 Mind Map Generator")
topic = st.text_input("Enter a topic", "Data Science")
if st.button("Generate"):
    bullets = mind_map_bullets(topic)
    st.write("Use these nodes to draw a mind map:")
    for b in bullets:
        st.markdown(f"- {b}")
