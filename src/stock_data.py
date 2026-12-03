import yfinance as yf
import pandas as pd


def fetch_stock_data(symbol: str, period: str = "1mo") -> pd.DataFrame:
    """
    Fetch historical stock data for an NSE-listed company.
    """

    ticker_symbol = symbol.upper().strip()

    if not ticker_symbol.endswith(".NS"):
        ticker_symbol += ".NS"

    stock = yf.Ticker(ticker_symbol)
    data = stock.history(period=period)

    return data
