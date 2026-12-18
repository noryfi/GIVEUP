import streamlit as st

nama = st.session_state["nama"]
st.title("Hallo", {nama}, "!👋")
