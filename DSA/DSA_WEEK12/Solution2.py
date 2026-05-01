import requests
from bs4 import BeautifulSoup

url = "https://www.imdb.com/title/tt23790740/"
r = requests.get(url)
s = BeautifulSoup(r.text,"html.parser")

story = s.find("span",{"data-testid":"plot-xl"}).text
print(story)

rev = s.find_all("div",{"data-testid":"review-content"})[:3]
for x in rev:
    print(x.text.strip())
