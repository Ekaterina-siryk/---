import requests
from bs4 import BeautifulSoup

# Определяем список ключевых слов:
KEYWORDS = ['дизайн', 'фото', 'web', 'python']


url = 'https://habr.com/ru/articles/'


response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')


articles = soup.find_all('article')
matching_articles = []

for article in articles:
    title = article.find('h2').text
    link = 'https://habr.com' + article.find('a')['href']
    date = article.find('time')['datetime']


    if any(keyword in title.lower() for keyword in KEYWORDS):
        matching_articles.append(f"{date} – {title} – {link}")


for match in matching_articles:
    print(match)

