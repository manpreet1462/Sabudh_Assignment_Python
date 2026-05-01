import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

def scrape_indian_express():
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    try:
        response = requests.get('https://indianexpress.com/', headers=headers)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Error fetching page: {e}")
        return pd.DataFrame()

    soup = BeautifulSoup(response.content, 'html.parser')
    articles_data = []

    headlines = soup.find_all(['h2', 'h3', 'h4'])
    
    for headline in headlines[:30]:
        link_tag = headline.find('a')
        if not link_tag or not link_tag.get('href'):
            continue
            
        title = link_tag.get_text(strip=True)
        link = link_tag['href']
        
        if not title:
            continue
            
        if not link.startswith('http'):
            link = 'https://indianexpress.com' + link

        try:
            time.sleep(1)
            article_response = requests.get(link, headers=headers)
            article_response.raise_for_status()
            article_soup = BeautifulSoup(article_response.content, 'html.parser')
            
            article_text = ""
            content_blocks = article_soup.find_all('p')
            for block in content_blocks:
                text = block.get_text(strip=True)
                if text and len(text) > 10:
                    article_text += text + " "
            
            if article_text:
                articles_data.append({
                    'NEWS_TITLE_Manpreet Singh': title,
                    'NEWS_LINK': link,
                    'FULL_SCRAPED_TEXT': article_text.strip()
                })
                print(f"Scraped: {title}")
            
        except requests.RequestException as e:
            print(f"Failed to scrape: {link}")
            continue

    print(f"Total articles scraped: {len(articles_data)}")
    return pd.DataFrame(articles_data)

df = scrape_indian_express()
df.to_csv('scraped_news.csv', index=False)