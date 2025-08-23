import streamlit as st

st.title("📈 Activity Tracker (Local Session)")
if "tasks" not in st.session_state:
    st.session_state["tasks"] = []

task = st.text_input("Add task")
if st.button("Add"):
    if task.strip():
        st.session_state["tasks"].append({"task": task, "done": False})

for i, t in enumerate(st.session_state["tasks"]):
    cols = st.columns([0.1, 0.7, 0.2])
    done = cols[0].checkbox("", value=t["done"], key=f"chk_{i}")
    cols[1].write("~~" + t["task"] + "~~" if done else t["task"])
    if cols[2].button("Delete", key=f"del_{i}"):
        st.session_state["tasks"].pop(i)
        st.experimental_rerun()
