import yfinance as yf
import pandas as pd

# tickers
tickers = ['AAPL', 'MSFT', 'GOOGL', 'META', 'NVDA', 'TSLA']

# time period
start_date = '2020-01-01'
end_date = '2025-01-01'

# group_by = 'ticker' to get hierarchical columns
data = yf.download(tickers, start=start_date, end=end_date, group_by='ticker', auto_adjust=False)

# check what columns I got
print("Data columns:", data.columns)

# Safely extract adjusted close prices only for valid tickers
adj_close_dict = {}
for ticker in tickers:
    try:
        adj_close_dict[ticker] = data[ticker]['Adj Close']
    except KeyError:
        print(f"Warning: 'Adj Close' data not found for {ticker}")

# df
adj_close = pd.DataFrame(adj_close_dict)

# Preview
print(adj_close.head())

# Save to CSV one directory up into the 'data' folder
adj_close.to_csv('../data/historical_prices.csv')
