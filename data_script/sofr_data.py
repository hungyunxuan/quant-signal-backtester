import pandas as pd

# Replace with your actual file path
file_path = '/Users/hungyunxuan/Downloads/sofr_data.xlsx'
# file_path = '/Users/hungyunxuan/Downloads/data/sofr_data.xlsx'  # or just 'sofr_data.xlsx' if it's in the same directory

# Load Excel file
df = pd.read_excel(file_path, engine='openpyxl')

# Preview the data
print(df.head())

# Save DataFrame as CSV in the 'data' folder (one directory up)
repo_data_path = '/Users/hungyunxuan/Downloads/quant-signal-backtester/data/sofr_data.csv'

# Save as CSV
df.to_csv(repo_data_path, index=False)
print(f"SOFR data saved to: {repo_data_path}")
