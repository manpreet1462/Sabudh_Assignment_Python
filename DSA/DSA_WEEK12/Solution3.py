import requests
from bs4 import BeautifulSoup
import pandas as pd

r = requests.get("https://en.wikipedia.org/wiki/Solar_storm")
s = BeautifulSoup(r.text,"html.parser")

data = []
i = 1
for tag in s.find_all('a'):
    href = tag.get('href')
    if href:
        data.append([i, tag.name, href])
        i += 1

df = pd.DataFrame(data, columns=["sl.no","hyperlink tag","link"])
print(df)
