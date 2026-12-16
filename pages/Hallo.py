import streamlit as st

st.title("Sebelum itu, Kita kenalan dulu🤝")

nama = st.text_input("Siapa namamu?")
minuman = st.selectbox("Minuman favoritmu apa?", "Teh", "kopi", "yang lain...")

if minuman == "yang lain...":
  minuman_lain = st.text_input("Apa minuman favoritmu?")

Hobi = st.text_input("Apa hobimu?")

Hobi = Hobi.lower()

if "koding", "coding", "programmer" in Hobi:
  st.write("programmer? Keren juga 📝")

elif "Lari", "berlari", "bulu tangkis", "sepeda", "bersepeda", "sepak bola" in Hobi:
  st.write("waw, atletis ya, bagus-bagus 📝")

else:
  st.write("Hmmm...., Aku baru tau hobi ini. Menarik-Menarik")
