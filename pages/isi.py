import streamlit as st
from dataset import data
from streamlit_app import firs
from sklearn.naive_bayes import MultinomialNB
from sklearn.feature_extraction.text import TfidfVectorizer

st.sidebar.title("SelfTional")

cerita = [item["cerita"] for item in data]
emosi = [item["emosi"] for item in data]


kol1, kol2 = st.columns([2, 1])
tab1, tab2, tab3 = st.tabs(["Tracker", "Analisis", "Psyfriend's AI"])
with st.container():
    with tab1:
        if "nama" in st.session_state:
            nama = st.session_state["nama"]
            st.title(f"Halo, {nama}!")
        
        with tab1:
            with kol1:
                reting = st.slider("Bagaimana Retingmu Hari ini?", 1, 10, 1)
                if reting >= 1 and reting <= 2:
                    with kol2:
                        st.write("Bahagia")
                    
                elif reting >= 3 and reting <=4:
                    with kol2:
                        st.write("senang")
                    
                elif reting >= 5 and reting <=6:
                    with kol2:
                        st.write("biasa saja")
                    
                elif reting >= 7 and reting <=8:
                    with kol2:
                        st.write("sedih")
                    
                elif reting >= 9 and reting <= 10:
                    with kol2:
                        st.write("depresi")
   
   
        

with tab2:
    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(cerita)
    model = MultinomialNB()
    model.fit(X, emosi)
    
    st.title("Apa Yang kamu rasakan? coba ceritakan di sini!")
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

with st.sidebar:
    st.page_link(firs)
