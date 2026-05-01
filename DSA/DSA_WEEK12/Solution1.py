import requests
from bs4 import BeautifulSoup

r = requests.get("https://en.wikipedia.org/wiki/Main_Page")
s = BeautifulSoup(r.text,"html.parser")
for h in s.find_all(['h1','h2','h3','h4','h5','h6']):
    print(h.text.strip())
