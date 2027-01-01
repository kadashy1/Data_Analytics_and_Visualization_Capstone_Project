import requests
from openpyxl import Workbook
from collections import Counter
from pathlib import Path

# this code requires Jobs_API.py to be running locally to collect the data through the api
url = 'http://127.0.0.1:5000/data/all'
response = requests.get(url)
response.raise_for_status()
data = response.json()

wb = Workbook()
ws = wb.active
ws.title = 'Job Postings'

location_jobs = Counter(item['Location'] for item in data)

ws.append(["Location", "Jobs"])

for loc, jobs in location_jobs.items():
    ws.append([loc, jobs])

output_file = Path(__file__).resolve().parent / 'job-postings.xlsx'
wb.save(output_file)
print(f"data successfully stored in: {output_file}")
