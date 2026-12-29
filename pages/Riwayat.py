import streamlit as st
import pandas as pd
import plotly.express as px

if "riwayat" not in st.session_state:
    st.session_state["riwayat"] = {}

riwayat = st.session_state["riwayat"]

if riwayat:

    data = []

    for tanggal, isi in riwayat.items():
        data.append({
            "Tanggal": tanggal,
            "Rating": isi["rating"],
            "Emosi": isi["emosi"]
        })

    df = pd.DataFrame(data)

    df["Tanggal"] = pd.to_datetime(df["Tanggal"])
    df = df.sort_values("Tanggal")

    fig = px.line(
        df,
        x="Tanggal",
        y="Rating",
        line_shape="spline"
    )

    fig.update_traces(
        line=dict(color="#e75480", width=2)
    )

    fig.update_layout(
        template="plotly_dark",
        showlegend=False
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("Belum ada riwayat emosi.")

with st.sidebar:
    st.page_link("pages/isi.py", label="Welcome")
    st.page_link("pages/Riwayat.py", label="Riwayat")
