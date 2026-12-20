import streamlit as st

def Luk():

    st.sidebar.title("EmotionalTrack")

    st.title("Selamat datang di MoodTracker!")
    st.header("Kenali Emosimu dengan baik")
    st.info("ini projeck ke 2, karena projeck pertama membutuhkan waktu lebih lama. mungkin next kompetisi")
    if st.button("MULAI"):
        st.switch_page("pages/Hallo.py")

awal = st.Page(Luk, title="beranda", default=True)
inti = st.Page("pages/Hallo.py", title="Hallo")
firs = st.Page("pages/isi.py", title="Welcome")

pg = st.navigation([awal, inti, firs], position= "hidden")

with st.sidebar:
    st.page_link(firs, label="Welcome")

pg.run()
