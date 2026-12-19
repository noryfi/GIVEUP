import streamlit as st
from dataset import data
from sklearn.naive_bayes import MultinomialNB
from sklearn.feature_extraction.text import TfidfVectorizer



cerita = [item["cerita"] for item in data]
emosi = [item["emosi"] for item in data]

tab1, tab2, tab3 = st.tabs(["Tracker", "Curhat", "pre-projeck"])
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

        st.write(prediksi[0])

    
