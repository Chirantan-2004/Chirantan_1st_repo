import streamlit as st

st.title("🛠️ AI Tool Suggester")
goal = st.text_input("What do you want to achieve?", "Learn NLP faster")
if st.button("Suggest Tools"):
    st.write([
        "Hugging Face Datasets & Transformers",
        "LangChain or LlamaIndex for orchestration",
        "Kaggle for practice datasets",
        "Weights & Biases for experiment tracking",
    ])
