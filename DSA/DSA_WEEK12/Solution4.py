import pandas as pd

url = "https://www.screener.in/screens/92669/best-long-term-stocks/"
tables = pd.read_html(url)
tables[0].to_csv("output.csv", index=False)
