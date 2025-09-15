import requests
import os 
import time
import csv
from dotenv import load_dotenv
load_dotenv()

#Personal API key from our Polygon account
POLYGON_API_KEY = os.getenv("POLYGON_API_KEY")
#Limit the number of requests(default is 100, Max is 1000)
LIMIT = 1000

url = f'https://api.polygon.io/v3/reference/tickers?market=stocks&active=true&order=asc&limit={LIMIT}&sort=ticker&apiKey={POLYGON_API_KEY}'

response = requests.get(url)
tickers = []

#Append the tickers to our list for the first page
data = response.json()
print(data)
for ticker in data['results']:
    tickers.append(ticker) 

#Since it is paginated, we fetch the data from the next pages until there are no more pages left
while 'next_url' in data:
    response = requests.get(data['next_url'] + f'&apiKey={POLYGON_API_KEY}')
    data = response.json()
    print(data["status"])
    for ticker in data['results']:
        tickers.append(ticker)
    time.sleep(12)

example_ticker = {'ticker': 'BAYAR', 
                  'name': 'Bayview Acquisition Corp Right',
                  'market': 'stocks', 'locale': 'us',
                  'primary_exchange': 'XNAS', 
                  'type': 'RIGHT', 
                  'active': True, 
                  'currency_name': 'usd', 
                  'cik': '0001969475', 
                  'composite_figi': 'BBG01KT6G6L5',
                  'share_class_figi': 'BBG01KT6G7L3',
                  'last_updated_utc': '2025-09-15T06:04:58.614856331Z'}

# Write tickers to CSV:
fieldnames = list(example_ticker.keys())
output_csv = 'tickers.csv'
with open(output_csv, mode="w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    for t in tickers:
        row = {key: t.get(key, '') for key in fieldnames}
        writer.writerow(row)
print(f'Wrote {len(tickers)} rows to {output_csv}')





