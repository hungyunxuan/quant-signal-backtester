import yfinance as yf

# Your selected tickers
tickers = ['AAPL', 'MSFT', 'GOOGL', 'META', 'NVDA', 'TSLA']

# Download volume data
volume_data = yf.download(tickers, start="2020-01-01", end="2025-08-08")['Volume']
volume_data = volume_data.reset_index()


# Preview and save
print(volume_data.head())
# volume_data.to_csv("data/volume_data.csv")

repo_data_path = '/Users/hungyunxuan/Downloads/quant-signal-backtester/data/vol_data.csv'

volume_data.to_csv(repo_data_path, index=False)


