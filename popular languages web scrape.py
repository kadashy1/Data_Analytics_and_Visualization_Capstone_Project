from bs4 import BeautifulSoup
import requests
import pandas as pd
url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DA0321EN-SkillsNetwork/labs/datasets/Programming_Languages.html"
data = requests.get(url).text
soup = BeautifulSoup(data, 'html.parser')
table = soup.find('table')
table_rows = table.find_all('tr')
list = []
for tr in table_rows:
    td = tr.find_all('td')
    row = [tr.text for tr in td]
    list.append(row)

df = pd.DataFrame(list, columns=["No.", "Language", "Created By", "Average Annual Salary", "Learning Difficulty"])
df.drop(df.head(1).index, inplace=True)
print(df)
output_path = (
    r'C:\Study\Data Analytics and Visualization Capstone Project'
    r'\Data\Cleaned\popular_languages.csv'
)

df.to_csv(output_path, index=False)
