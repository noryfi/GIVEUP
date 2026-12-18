import streamlit as st

def UI():
  st.title("Sebelum itu, Kita kenalan dulu🤝")

  nama = st.text_input("Siapa namamu?")
  minuman = ["Teh", "kopi", "yang lain..."]
  pilihan = st.selectbox("Minuman favoritmu apa?", options = minuman)

  if pilihan == "yang lain...":
    minuman_lain = st.text_input("Apa minuman favoritmu?")

  Hobi = st.text_input("Apa hobimu?")

  Hobi = Hobi.lower()

  if any(k in Hobi for k in ["koding", "coding", "programmer"]):
    st.write("programmer? Keren juga 📝")

  elif any(k in Hobi for k in ["Lari", "berlari", "bulu tangkis", "sepeda", "bersepeda", "sepak bola", "berenang", "basket"]):
    st.write("waw, atletis ya, bagus-bagus 📝")

  else:
      st.write("Hmmm...., Aku baru tau hobi ini. Menarik-Menarik")


  if st.button("Lanjut"):
    if nama and minuman and pilihan:
      st.switch_page("")

    else:
      st.warning("Isi semua dulu! Baru ganti")

firs = st.page("pages/isi.py", title="Welcome")
pg = st.navigation([firs])

ps.run()
