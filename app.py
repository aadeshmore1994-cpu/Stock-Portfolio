import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="AI Stock Dashboard", layout="wide")

# -----------------------------
# 🔍 SEARCH BAR
# -----------------------------
st.title("📊 AI Stock Dashboard")

search = st.text_input("🔍 Search Stock (e.g. RELIANCE, TCS, INFY)")

# -----------------------------
# 📈 FUNCTION: STOCK CHART
# -----------------------------
def get_chart(symbol):
    data = yf.Ticker(symbol + ".NS")
    hist = data.history(period="6mo")

    fig = go.Figure()
    fig.add_trace(go.Candlestick(
        x=hist.index,
        open=hist['Open'],
        high=hist['High'],
        low=hist['Low'],
        close=hist['Close']
    ))

    fig.update_layout(height=400, margin=dict(l=10, r=10, t=30, b=10))
    return fig


# -----------------------------
# 📊 SHOW SEARCH RESULT
# -----------------------------
if search:
    try:
        ticker = yf.Ticker(search + ".NS")
        info = ticker.history(period="1d")

        price = info["Close"].iloc[-1]
        prev = info["Open"].iloc[-1]
        change = price - prev
        pct = (change / prev) * 100

        col1, col2 = st.columns([1,2])

        col1.metric(search, f"₹{price:.2f}", f"{pct:.2f}%")

        with col2:
            st.plotly_chart(get_chart(search), use_container_width=True)

    except:
        st.error("Stock not found")


# -----------------------------
# ⭐ WATCHLIST
# -----------------------------
# -----------------------------
# ⭐ DYNAMIC WATCHLIST (FIXED)
# -----------------------------
st.sidebar.header("⭐ Watchlist")

# Initialize session state
if "watchlist" not in st.session_state:
    st.session_state.watchlist = ["RELIANCE", "TCS"]

# --- ADD STOCK ---
new_stock = st.sidebar.text_input("Add Stock", key="add_stock")

if st.sidebar.button("➕ Add Stock"):
    if new_stock:
        stock = new_stock.upper().strip()
        if stock not in st.session_state.watchlist:
            st.session_state.watchlist.append(stock)
            st.sidebar.success(f"{stock} added")
            st.rerun()

# --- REMOVE STOCK ---
if st.session_state.watchlist:
    remove_stock = st.sidebar.selectbox(
        "Remove Stock",
        st.session_state.watchlist,
        key="remove_stock"
    )

    if st.sidebar.button("❌ Remove Stock"):
        st.session_state.watchlist.remove(remove_stock)
        st.sidebar.warning(f"{remove_stock} removed")
        st.rerun()

# -----------------------------
# 📊 DISPLAY WATCHLIST
# -----------------------------
st.subheader("📊 Watchlist")

if not st.session_state.watchlist:
    st.info("No stocks in watchlist. Add from sidebar 👈")
else:
    cols = st.columns(4)

    for i, stock in enumerate(st.session_state.watchlist):
        try:
            data = yf.Ticker(stock + ".NS").history(period="1d")

            if data.empty:
                raise ValueError("No data")

            price = data["Close"].iloc[-1]
            open_p = data["Open"].iloc[-1]
            pct = ((price - open_p) / open_p) * 100

            with cols[i % 4]:
                st.metric(stock, f"₹{price:.0f}", f"{pct:.2f}%")

                hist = yf.Ticker(stock + ".NS").history(period="5d")["Close"]
                st.line_chart(hist)

        except:
            with cols[i % 4]:
                st.error(f"{stock} ❌")

# -----------------------------
# 💼 PORTFOLIO
# -----------------------------
st.sidebar.header("💼 Portfolio")

portfolio_input = st.sidebar.text_area(
    "Enter (SYMBOL, QTY, BUY_PRICE)",
    "RELIANCE,10,2500\nTCS,5,3500"
)

rows = []
for line in portfolio_input.split("\n"):
    try:
        s, q, p = line.split(",")
        rows.append({"Stock": s, "Qty": int(q), "Buy": float(p)})
    except:
        pass

df = pd.DataFrame(rows)

if not df.empty:
    df["CMP"] = df["Stock"].apply(lambda x: yf.Ticker(x + ".NS").history(period="1d")["Close"].iloc[-1])
    df["Invested"] = df["Qty"] * df["Buy"]
    df["Current"] = df["Qty"] * df["CMP"]
    df["PnL"] = df["Current"] - df["Invested"]
    df["Return %"] = (df["PnL"] / df["Invested"]) * 100

    st.subheader("📊 Portfolio Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric("Invested", f"₹{df['Invested'].sum():,.0f}")
    col2.metric("Current", f"₹{df['Current'].sum():,.0f}")
    col3.metric("P&L", f"₹{df['PnL'].sum():,.0f}", f"{df['Return %'].mean():.2f}%")

    st.dataframe(df)


# -----------------------------
# 🌐 GOOGLE FINANCE EMBED
# -----------------------------
st.subheader("🌐 Google Finance View")

google_symbol = search if search else "NSE:RELIANCE"

st.components.v1.iframe(
    f"https://www.google.com/finance/quote/{google_symbol}:NSE",
    height=600
)