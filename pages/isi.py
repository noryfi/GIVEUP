import streamlit as st
from dataset import data
from streamlit_app import firs
from sklearn.naive_bayes import MultinomialNB
from sklearn.feature_extraction.text import TfidfVectorizer

st.sidebar.title("EmotionalTrack")

cerita = [item["cerita"] for item in data]
emosi = [item["emosi"] for item in data]

col1, col2 = st.columns([2, 1])

tab1, tab2, tab3 = st.tabs(["Tracker", "Curhat", "Psyfriend's AI"])
with tab1:
    if "nama" in st.session_state:
        nama = st.session_state["nama"]
        st.title(f"Halo, {nama}!")

    

with tab2:
    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(cerita)
    model = MultinomialNB()
    model.fit(X, emosi)
    
    st.title("Ada masalah? Cerita aja disini")
    
    cerita_user = st.chat_input("ceritakan apapun")
    
    if cerita_user:
        hasil = vectorizer.transform([cerita_user])
        prediksi = model.predict(hasil)

         if "sedih" in prediksi:
            with col1:
                st.image("https://preview.redd.it/in-the-amazing-digital-circus-sideshow-2026-ragatha-wears-a-v0-bzuq50cwfb7i1.jpeg?width=640&crop=smart&auto=webp&s=8514034b26d6b9d62464b0abaf8ea9ca5882de84")
            with col2:
                st.write("tes")
        
        st.write(prediksi[0])
       
with tab3:
    st.info("ini akan menjadi projeck pribadi saya atau mungkin algonova mengadakan kompetisi seperti ini, mungkin projeck ini yang saya akan kerjakan.")

with st.sidebar:
    st.page_link(firs)
