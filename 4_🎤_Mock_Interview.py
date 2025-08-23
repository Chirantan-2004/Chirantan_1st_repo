import streamlit as st
from backend.interview import next_question, evaluate_answer

st.title("🎤 Mock Interview")
topic = st.selectbox("Topic", ["general", "python", "ml"])
if st.button("Next Question"):
    st.session_state['q'] = next_question(topic)

q = st.session_state.get('q', "Click 'Next Question' to begin.")
st.info(q)

answer = st.text_area("Your answer")
if st.button("Evaluate"):
    st.write(evaluate_answer(answer))
