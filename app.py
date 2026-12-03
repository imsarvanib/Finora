import streamlit as st
from src.stock_data import fetch_stock_data

# Page configuration
st.set_page_config(
    page_title="Finora | AI Stock Research",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Finora")
st.subheader("Your AI-powered Indian Stock Research Assistant")

st.write(
    "Research Indian stocks, explore market trends, "
    "and understand stock performance with AI."
)

# Sidebar navigation
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go to",
    ["Dashboard", "Stock Analysis", "Compare Stocks", "Watchlist"]
)

if page == "Dashboard":
    st.header("Market Research Dashboard")
    st.info("Welcome to Finora!")

elif page == "Stock Analysis":
    st.header("Stock Analysis")

    symbol = st.text_input(
        "Enter NSE stock symbol",
        placeholder="RELIANCE"
    )

    period = st.selectbox(
        "Select historical period",
        ["1mo", "3mo", "6mo", "1y", "2y", "5y"]
    )

    if st.button("Fetch Stock Data"):
        if not symbol.strip():
            st.warning("Please enter a stock symbol.")
        else:
            with st.spinner("Fetching stock data..."):
                try:
                    data = fetch_stock_data(symbol, period)

                    if data.empty:
                        st.warning("No stock data found. Check the symbol.")
                    else:
                        st.success(f"Data fetched for {symbol.upper()}")

                        latest = data.iloc[-1]

                        col1, col2, col3 = st.columns(3)

                        col1.metric("Latest Close", f"₹{latest['Close']:.2f}")
                        col2.metric("Day High", f"₹{latest['High']:.2f}")
                        col3.metric("Day Low", f"₹{latest['Low']:.2f}")

                        st.subheader("Historical Stock Data")
                        st.dataframe(data, use_container_width=True)

                except Exception as e:
                    st.error(f"Unable to fetch stock data: {e}")

elif page == "Compare Stocks":
    st.header("Compare Stocks")
    st.info("Stock comparison feature is coming soon.")

elif page == "Watchlist":
    st.header("My Watchlist")
    st.info("Watchlist feature is coming soon.")
