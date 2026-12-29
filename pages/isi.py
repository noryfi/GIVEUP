import streamlit as st
import time
from datetime import datetime
from zoneinfo import ZoneInfo
from dataset import data
from streamlit_app import firs
from sklearn.naive_bayes import MultinomialNB
from sklearn.feature_extraction.text import TfidfVectorizer

st.sidebar.title("SelfTional")
if "nama" in st.session_state:
        nama = st.session_state["nama"]

st.sidebar.header(f"Halo, {nama}!")

cerita = [item["cerita"] for item in data]
emosi = [item["emosi"] for item in data]


kol1, kol2 = st.columns([2, 1])
tab1, tab2, tab3 = st.tabs(["Tracker", "Analisis", "Psyfriend's AI"])

with tab1:
    kol1, kol2 = st.columns([2, 1])

    with kol1:
        reting = st.slider("Bagaimana Retingmu Hari ini?", 1, 10, 1)

        if reting >= 1 and reting <= 2:
                tion = "bahagia"
                with kol2:
                        with st.spinner("tunggu sebentar", show_time=True):
                                time.sleep(3)
                                st.image("★-emoji-★.jpeg", caption="Joyful/Gembira")

        elif reting >= 3 and reting <= 4:
            tion = "senang"
            with kol2:
                    with st.spinner("tunggu sebentar", show_time=True):
                        time.sleep(3)
                        st.image("957718676985267477.jpeg", caption="Happy/Senang")

        elif reting >= 5 and reting <= 6:
            tion = "netral"
            with kol2:
                    with st.spinner("tunggu sebentar", show_time=True):
                        time.sleep(3)
                        st.image("download.jpeg", caption="Normal/Biasa")

        elif reting >= 7 and reting <= 8:
            tion = "sedih"
            with kol2:
                    with st.spinner("tunggu sebentar", show_time=True):
                        time.sleep(3)
                        st.image("585679126570216754.jpeg", caption="Sad/Sedih")

        elif reting >= 9 and reting <= 10:
            tion = "depresi"
            with kol2:
                    with st.spinner("tunggu sebentar", show_time=True):
                        time.sleep(3)
                        st.image("butterfly effect.jpeg", caption="Hidupmu tidak seburuk itu, kamu yakin?", width= 200)

        tanggal = datetime.now(
            ZoneInfo("Asia/Jakarta")
        ).strftime("%Y-%m-%d")

        if "riwayat" not in st.session_state:
            st.session_state["riwayat"] = {}

        if st.button("simpan"):
            st.session_state["riwayat"][tanggal] = {
                "rating": reting,
                "emosi": tion,
            }
            st.success("Berhasil Tersimpan!")
        st.write(st.session_state["riwayat"])
        
          
   
        

with tab2:
    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(cerita)
    model = MultinomialNB()
    model.fit(X, emosi)
    
    st.header("Apa Yang kamu rasakan? coba ceritakan di sini!")
    st.info("Ai ini masih dalam tahap Belajar, jadi tidak terlalu akurat. Jadi tunggu Update ya😊")    
    with st.container():
        cerita_user = st.chat_input("ceritakan apapun")
    
        if cerita_user:
            hasil = vectorizer.transform([cerita_user])
            prediksi = model.predict(hasil)
        
            if "sedih" in prediksi:
                st.image("bahan.png")
                st.write("aku tahu ini berat buat kamu. Tetap semangat ya, kami yakin kamu pasti bisa")

            elif "bahagia" in prediksi:
                st.write("bahagia")

            elif "depresi" in prediksi:
                st.write("bro...., can we talk?")
       
with tab3:
    st.info("ini akan menjadi projeck pribadi saya atau mungkin algonova mengadakan kompetisi seperti ini, mungkin projeck ini yang saya akan kerjakan.")
    st.image("ijin kompe.jpeg")    

with st.sidebar:
    st.page_link("pages/isi.py", label="Welcome")
    st.page_link("pages/Riwayat.py", label="Riwayat")
