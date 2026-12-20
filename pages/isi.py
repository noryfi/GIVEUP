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
    with col1:
        st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRgz7caP3qqR8UTcOI9QSBC-znaEAiIlxO181n64kMLaJG8Lsd2535o0HA&s=10", width=230)
    with col2:
        st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQqYC2_Xmrra7zn_PZpHISia66HipmBF0__0qf3mIS_xQ&s=10")
    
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
        
        st.write(prediksi[0])
       
with tab3:
    st.info("ini akan menjadi projeck pribadi saya atau mungkin algonova mengadakan kompetisi seperti ini, mungkin projeck ini yang saya akan kerjakan.")

with st.sidebar:
    st.page_link(firs)
