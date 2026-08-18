# URL 주소 저장하기
import os, requests
from bs4 import BeautifulSoup
os.chdir(r'D:\wi\lab\do-it-py\p06')
f = open('links.txt', 'w')
url = 'https://news.daum.net'
soup = BeautifulSoup(requests.get(url).text, 'lxml')
for i in soup.find_all('ul', {'class': 'list_newsheadline2'}):
    for j in i.find_all('li'):
        f.write(i.find_all('a')[0].get('href')+'\n')
f.close()


# 기사 본문을 파일로 저장하기
article1 = 'https://v.daum.net/v/20260604142010067'
soup = BeautifulSoup(requests.get(article1).text, 'lxml')
f = open('article_1.txt', 'w', encoding='utf8')
for i in soup.find_all('p'):
    f.write(i.text)
f.close()


# 기사 제목, 본문, 하이퍼링크를 파일로 저장하기
url = 'https://news.daum.net/'
soup = BeautifulSoup(requests.get(url).text, 'lxml')
f = open('article_total.txt', 'w', encoding='utf8')
for i in soup.find_all('div', {'class': 'box_news_headline2'}):
    try:
        f.write(i.text + '\n')
        f.write(i.find_all('a')[0].get('href') + '\n')
        soup2 = BeautifulSoup(requests.get(i.find('a').get('href')).text, 'lxml')
        for j in soup2.find_all('p'):
            f.write(j.text)
    except:
        pass
f.close()


# 웹 크롤링 실행 파일 만들기
# %pip install pyinstaller

import datetime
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