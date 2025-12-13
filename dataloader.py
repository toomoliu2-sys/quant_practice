import numpy as np
import yfinance as yf
import pandas as pd

def load_data(ticker: str, period: str, interval: str) -> pd.DataFrame:
    print(f'Downloading {ticker} from yahoo finance...')
    
    Ticker = yf.Ticker(ticker)
    df = Ticker.history(period=period, interval=interval)

    return df