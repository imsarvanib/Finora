import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Finora | AI Stock Research",
    page_icon="📈",
    layout="wide"
)

# Application title
st.title("📈 Finora")
st.subheader("Your AI-powered Indian Stock Research Assistant")

st.write(
    "Research Indian stocks, explore market trends, "
    "and understand stock performance with AI."
)

# Sidebar
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Dashboard", "Stock Analysis", "Compare Stocks", "Watchlist"]
)

# Main content
if page == "Dashboard":
    st.header("Market Research Dashboard")
    st.info("Welcome to Finora! Your stock research workspace.")

    st.subheader("Get Started")
    st.write("Select Stock Analysis from the sidebar to explore a stock.")

elif page == "Stock Analysis":
    st.header("Stock Analysis")
    symbol = st.text_input(
        "Enter an NSE stock symbol",
        placeholder="RELIANCE"
    )
    if symbol:
        st.write(f"You entered: {symbol.upper()}")

elif page == "Compare Stocks":
    st.header("Compare Stocks")
    st.write("Compare the performance of two Indian stocks.")

elif page == "Watchlist":
    st.header("My Watchlist")
    st.write("Your saved stocks will appear here.")
