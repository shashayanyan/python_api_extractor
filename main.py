import requests
import pandas as pd
from sqlalchemy import create_engine

db_url = 'postgresql://admin:admin@localhost:2345/covid_data'

log_line = "=" * 50 + "\n"
# Extract : 
# Fetch COVID-19 data form an open API
url = "https://api.covid19api.com/dayone/country/us"
response = requests.get(url)
data = response.json()

print(data[0])  # Print the first record to verify the data structure

# Convert to DataFrame
df = pd.DataFrame(data)
print(df.head())  # Print the first few rows of the DataFrame


print(f"\n{log_line}Data extraction complete.{log_line}\n")


# Transform :
# Keep only relevant columns
df_clean = df[["Date", "Confirmed", "Deaths", "Recovered"]].copy()

# Convert date to proper datetime format
df_clean["Date"] = pd.to_datetime(df_clean["Date"])

# Handle missing values
df_clean.fillna(0, inplace=True)

print(df_clean.tail())  # Print the last few rows of the cleaned DataFrame

print(f"\n{log_line}Data transformation complete.{log_line}\n")


# Load :

# Connect to DB
engine = create_engine(db_url)

# Load data into PostgreSQL
df_clean.to_sql('covid_api_data', con=engine, if_exists='replace', index=False)

print(f"\n{log_line}Data loading complete.{log_line}\n")