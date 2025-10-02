import requests
import openai
import os
from dotenv import load_dotenv
import csv

load_dotenv()

POLYGON_API_KEY = os.getenv("POLYGON_API_KEY")
LIMIT = 1000

url = f"https://api.polygon.io/v3/reference/tickers?market=stocks&active=true&order=asc&limit={LIMIT}&sort=ticker&apiKey={POLYGON_API_KEY}"

response = requests.get(url=url)

tickers = list()
data = response.json()

if data.get('results'):
    for ticker in data.get('results'):
        tickers.append(ticker)

while 'next_url' in data:
    print('requesting next page....', data['next_url'])
    response = requests.get(data['next_url'] + f'&apiKey={POLYGON_API_KEY}')
    data = response.json()
    print(data)
    if data.get('results'):
        for ticker in data.get('results'):
            tickers.append(ticker)

print(len(tickers))

example_ticker ={'ticker': 'HTAB', 
                 'name': 'Hartford Schroders Tax-Aware Bond ETF', 
                 'market': 'stocks', 
                 'locale': 'us', 
                 'primary_exchange': 'ARCX', 
                 'type': 'ETF', 
                 'active': True, 
                 'currency_name': 'usd', 
                 'cik': '0001501825', 
                 'composite_figi': 'BBG00KN8FJK2', 
                 'share_class_figi': 'BBG00KN8FKD7', 
                 'last_updated_utc': '2025-10-01T06:06:06.417184109Z'}

# Write tickers to CSV with the same schema as example_ticker
csv_columns = list(example_ticker.keys())
csv_file = 'tickers.csv'

with open(csv_file, 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=csv_columns)
    writer.writeheader()
    for ticker in tickers:
        # Only write keys that match the schema
        row = {key: ticker.get(key, '') for key in csv_columns}
        writer.writerow(row)

print(f"Wrote {len(tickers)} tickers to {csv_file}")