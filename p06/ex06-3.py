# 웹 크롤링 기본 환경 준비하기
import os, re, requests
from bs4 import BeautifulSoup
os.chdir(r'D:\wi\lab\do-it-py\p06')
news = 'https://news.daum.net'
res = requests.get(news)
res.encoding = 'utf-8'
soup = BeautifulSoup(res.text, 'lxml')
soup


# 머리기사 제목 추출하기
# <div> 태그 속성값 확인하기
# find_all로 <div> 내용 추출하기
soup.find_all('div', {'class': 'cont_thumb'})
soup


# 반복문으로 기사 제목 모두 추출하기
for i in soup.find_all('div', {'class': 'cont_thumb'}):
    print(i.text)
    
    
# 하이퍼링크 주소 추출하기
# <a> 태그만 추출하기
import requests
from bs4 import BeautifulSoup
url = 'https://news.daum.net/economy'
res = requests.get(url)
res.encoding = 'utf-8'
soup = BeautifulSoup(res.text, 'lxml')
soup.find_all('a')[:5]


# href 속성값 추출하기
# a.get('속성')
for i in soup.find_all('a')[:5]:
    print(i.get('href'))


# 원하는 영역에서 하이퍼링크 모두 추출하기
# find_all로 <a> 태그 추출하기
for i in soup.find_all('ul', {'class': 'list_newsheadline2'}):
    print(i.find_all('a'))


# get으로 href 속성값 구하기
# for i in soup.find_all('ul', {'class': 'list_newsheadline2'}):
#     print(i.find_all('a').get('href'))


for i in soup.find_all('ul', {'class': 'list_newsheadline2'}):
    print(i.find('a').get('href'))
    


# 기사 제목과 내용을 한꺼번에 추출하기
# 웹 문서를 뷰티풀수프 객체에 저장하기
article1 = 'https://v.daum.net/v/20260519110234159'
soup2 = BeautifulSoup(requests.get(article1).text, 'lxml')
# 기사 내용 가져오기
for i in soup2.find_all('p'):
    print(i.text)
    

# 기사 제목 가져오기
headline = soup.find_all('strong', {'class': 'tit_txt'})
print(headline[0].text)


# 하이퍼링크된 모든 기사의 제목과 본문 추출하기
for i in headline:
    print(i.text.replace('\n', ''))



headline = soup.find_all('a', {'class': 'item_newsheadline2'})
for i in headline:
    print(i.text.replace('\n',''))

    soup3 = BeautifulSoup(requests.get(i.get('href')).text, 'lxml')
    
    for j in soup3.find_all('p'):
        print(j.text.replace('\n', ''))