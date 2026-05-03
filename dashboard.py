import streamlit as st
import pandas as pd
import yfinance as yf

st.set_page_config(page_title="Kendine Bir Yolcu | Finansal Terminal", layout="wide")

st.title("🚀 Finansal İstihbarat Terminali")
st.markdown("---")

hisseler = ["MSFT", "AMZN", "NVDA", "TRMET.IS"]

st.sidebar.title("🧭 Menü")
secim = st.sidebar.selectbox("Modül Seçin", ["Portföy Özeti", "Bilanço & Rasyolar (Canlı)"])

if secim == "Portföy Özeti":
    st.subheader("📊 Mevcut Portföy Fiyatları")
    for hisse in hisseler:
        try:
            t = yf.Ticker(hisse)
            fiyat = t.history(period="1d")['Close'].iloc[-1]
            st.metric(label=hisse, value=f"{fiyat:.2f} USD")
        except:
            st.error(f"{hisse} verisi şu an çekilemedi.")

elif secim == "Bilanço & Rasyolar (Canlı)":
    st.subheader("📈 Hisse Analizi ve Temel Göstergeler")
    
    analiz_verisi = []
    for hisse in hisseler:
        try:
            t = yf.Ticker(hisse)
            info = t.info
            analiz_verisi.append({
                "Hisse": hisse,
                "F/K (P/E)": info.get('forwardPE', 'N/A'),
                "PEG": info.get('pegRatio', 'N/A'),
                "Piyasa Değeri": info.get('marketCap', 'N/A')
            })
        except:
            continue
    
    df = pd.DataFrame(analiz_verisi)
    st.table(df)