import streamlit as st
import pandas as pd
import yfinance as yf

st.set_page_config(page_title="Kendine Bir Yolcu | Finansal Terminal", layout="wide")

st.title("🚀 Finansal İstihbarat Terminali")
st.markdown(f"**Hoş geldin Zeynep!** Portföyündeki hisselerin canlı durumu aşağıdadır.")

# Hisse listesi
hisseler = ["MSFT", "AMZN", "NVDA", "TRMET.IS"]

def verileri_cek(liste):
    veriler = []
    for hisse in liste:
        try:
            t = yf.Ticker(hisse)
            fiyat = t.history(period="1d")['Close'].iloc[-1]
            veriler.append({"Hisse": hisse, "Fiyat": round(fiyat, 2), "Durum": "Canlı"})
        except:
            veriler.append({"Hisse": hisse, "Fiyat": "Yükleniyor...", "Durum": "Bağlantı Bekliyor"})
    return pd.DataFrame(veriler)

st.sidebar.title("🧭 Menü")
secim = st.sidebar.selectbox("Modül Seçin", ["Portföy Özeti", "Bilanço & Rasyolar"])

if secim == "Portföy Özeti":
    st.subheader("📊 Canlı Portföy Durumu")
    df = verileri_cek(hisseler)
    st.table(df)
    st.success("Veriler küresel piyasalardan anlık çekilmektedir.")

elif secim == "Bilanço & Rasyolar":
    st.subheader("📈 Temel Analiz")
    st.write("PEG ve Nakit Akışı rasyoları burada analiz edilir.")