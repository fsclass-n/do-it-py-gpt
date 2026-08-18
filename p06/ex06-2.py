# 뷰티풀수프 설치하기
# pip install beautifulsoup4
import os, re, usecsv, requests
from bs4 import BeautifulSoup


# 웹 문서 자료를 가져와서 가공하기
# requests.get()으로 웹 사이트 정보 가져오기
url = 'http://quotes.toscrape.com'
# requests.get() 사용법
# html = requests.get(url)
# url 객체에 저장된 URL 주소에 해당하는 웹 사이트를 불러온다.
html = requests.get(url)
html


# html에 저장한 웹 사이트 자료 일부 추출
html.text[:100]


# 뷰티풀수프로 자료형 변환하기
# 뷰티풀수프 사용법
# BeautifulSoup(html.text, 'lxml')
# pip install lxml
html = requests.get(url)
soup = BeautifulSoup(html.text, 'lxml')
soup


type(html)


type(soup)


# 한 줄로 모든 명령을 실행하는 명령어 만들기
# soup = BeautifulSoup(requests.get(URL주소).text, 'lxml)
soup = BeautifulSoup(requests.get('http://quotes.toscrape.com/').text, 'lxml')


# 특정 태그에서 텍스트만 추출하기
# find_all로 원하는 태그만 모으기
# soup.find_all(찾아낼태그)
soup.find('title')


soup.find_all('span')


soup.find_all('span', {'class': 'text'})


# 태그에서 텍스트만 추출하기
quote = soup.find_all('span', {'class': 'text'})
quote[0]


quote[0].text


for i in quote:
    print(i.text)
    

'''
#### 웹 브라우저에서 특정 태그 찾아 명언 출력하기
- 정보의 위치 확인하기
- 콘솔 창에서 HTML 구조 파악하기
- 명언 일부를 입력해 위치 찾기
'''
# <div> 태그 안에 정의된 특정 클래스를 찾아가는 방법
soup.find_all('div', {'class': 'quote'})


soup.find_all('div', {'class':'quote'})[0]


soup.find_all('div', {'class': 'quote'})[0].text


print(soup.find_all('div', {'class': 'quote'})[0].text)


for i in soup.find_all('div', {'class': 'quote'}):
    print(i.text)