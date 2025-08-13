import yfinance as yf
import pandas as pd

# Define ticker for VIX index
vix = yf.download("^VIX", start="2020-01-01", end="2025-08-07")
vix = vix.reset_index()

# Preview and save
print(vix.head())
repo_data_path = '/Users/hungyunxuan/Downloads/quant-signal-backtester/data/vix_data.csv'


# Save to CSV inside your repo's data folder
vix.to_csv(repo_data_path, index=False)


