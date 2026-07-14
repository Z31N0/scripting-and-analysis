import requests
from bs4 import BeautifulSoup


res = requests.get('https://howest.be')
res.raise_for_status()
soup = BeautifulSoup(res.content, 'html.parser')
# print(soup.prettify())
# print(soup.title)
# print(soup.title.text)

for link in soup.find_all('a'):
    print(link.get('href'))