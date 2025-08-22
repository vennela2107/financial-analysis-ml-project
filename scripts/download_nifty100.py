import pandas as pd

# Source URL for Nifty 100 CSV
url = "https://www.niftyindices.com/IndexConstituent/ind_nifty100list.csv"

# Read the CSV directly from the URL
df = pd.read_csv(url)

# Keep only Symbol and Company Name columns
df = df[['Symbol', 'Company Name']]
df.columns = ['symbol', 'company_name']

# Add empty placeholders for website and logo
df['website'] = ''
df['logo'] = ''

# Save to the data folder
df.to_csv('data/company_list.csv', index=False)
print("✅ Nifty 100 company_list.csv created successfully in data/")
