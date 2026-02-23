import streamlit as st
import yfinance as yf
import time

# עיצוב בסיסי
st.set_page_config(page_title="StockLive", page_icon="📈")

st.title("📈 StockLive Terminal")

# תיבת חיפוש
symbol_input = st.text_input("הכנס סימבול (למשל TSLA, NVDA):", "TSLA")
search_button = st.button("חפש")

if "current_symbol" not in st.session_state:
    st.session_state.current_symbol = "TSLA"

if search_button:
    st.session_state.current_symbol = symbol_input

# הסוד של ליאן
if st.session_state.current_symbol.lower() in ["ליאן", "lian"]:
    st.balloons()
    st.metric(label="שם", value="ליאן")
    st.metric(label="מספר מזל", value="3")
else:
    try:
        ticker = yf.Ticker(st.session_state.current_symbol.upper())
        # שליבת נתונים בצורה פשוטה שמתאימה ללינק
        info = ticker.fast_info
        price = info['last_price']
        
        st.subheader(f"מניית {st.session_state.current_symbol.upper()}")
        st.metric(label="מחיר נוכחי (USD)", value=f"${price:.2f}")
        st.caption(f"עדכון אחרון: {time.strftime('%H:%M:%S')}")
        
        # ריענון אוטומטי כל 10 שניות
        time.sleep(10)
        st.rerun()
    except:
        st.error("לא נמצא סימבול כזה. נסה למשל TSLA")
