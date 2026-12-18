import streamlit as st

if "nama" in st.session_state:
    nama = st.session_state["nama"]
    st.title(f"Halo, {nama}!")

