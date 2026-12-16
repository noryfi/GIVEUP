import streamlit as st

st.sidebar.title("EmotionalTrack")

st.title("Selamat datang di MoodTracker!, Kenali emosimu dengan baik")
st.info("ini projeck ke 2, karena projeck pertama membutuhkan waktu lebih lama. mungkin next kompetisi")
if st.button("MULAI"):
    st.switch_page("pages/Hallo.py")
  
sembunyi = st.Page("streamlit_app.py", visibility="hidden")

pg = st.navigation([sembunyi])
pg.run()
