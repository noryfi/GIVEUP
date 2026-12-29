import streamlit as st

def Luk():

    st.sidebar.title("SelfTional")

    st.title("Selamat datang di SelfTional!")
    st.header("Kenali Emosimu dengan baik")
    st.info("ini projeck ke 2, karena projeck pertama membutuhkan waktu lebih lama. mungkin next kompetisi")
    if st.button("MULAI"):
        st.switch_page("pages/Hallo.py")

awal = st.Page(Luk, title="beranda", default=True)
inti = st.Page("pages/Hallo.py", title="Hallo")
firs = st.Page("pages/isi.py", title="Welcome")
riwat = st.Page("pages/riwayat.py", title="riwayat")

pg = st.navigation([awal, inti, firs, riwat], position= "hidden")

pg.run()
