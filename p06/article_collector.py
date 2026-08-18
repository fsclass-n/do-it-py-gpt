import datetime, os, requests
from bs4 import BeautifulSoup

os.chdir(r'D:\wi\lab\do-it-py\p06')
url = 'https://news.daum.net/economy'
f = open(str(datetime.date.today()) + 'articles.txt', 'w', encoding='utf-8-sig')
soup = BeautifulSoup(requests.get(url).content, 'lxml')

for i in soup.find_all('div', {'class': 'cont_thumb'}):
        try:
            f.write(i.find('strong').text + '\n')
            f.write(i.find('p').text + '\n')
            f.write('-' * 30 + '\n')
        except:
            pass

f.close()