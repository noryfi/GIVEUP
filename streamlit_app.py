import streamlit as st

def Luk():

    halo = st.Page("pages/Hallo.py", title="Hallo")
    pg = st.navigation([halo])

    st.sidebar.title("EmotionalTrack")

    st.title("Selamat datang di MoodTracker!, Kenali emosimu dengan baik")
    st.info("ini projeck ke 2, karena projeck pertama membutuhkan waktu lebih lama. mungkin next kompetisi")
    if st.button("MULAI"):
        st.switch_page("pages/Hallo.py")

awal = st.Page(Luk, title="beranda", default=True)
inti = st.Page("pages/Hallo.py", title="Hallo")

st.navigation([awal, inti])

pg.run()
