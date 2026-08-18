### 판다스로 아파트 실거래가 분석하기
#### 데이터프레임?
# - 2차원 표 형태의 자료구조로, 행과 열로 구성되어 있습니다. 
# - 각 열은 서로 다른 데이터 유형을 가질 수 있으며, 각 행은 관측값을 나타냅니다. 
# - 데이터프레임은 판다스 라이브러리에서 제공하는 주요 자료구조 중 하나로, 
# - 데이터를 효율적으로 저장하고 조작할 수 있도록 설계되었습니다.
# - 데이터프레임은 다양한 데이터 분석 작업에 사용되며, 
# - 데이터 정제, 변환, 시각화 등 다양한 기능을 제공합니다. 
# - 데이터프레임을 사용하면 데이터를 쉽게 필터링, 그룹화, 집계할 수 있으며, 
# - 다양한 통계적 분석과 머신러닝 모델링에도 활용됩니다. 
# - 데이터프레임은 특히 대규모 데이터셋을 다룰 때 유용하며, 
# - 데이터 과학자와 분석가들에게 널리 사용되는 도구입니다.

# pip install -U jupyter ipykernel notebook
# pip install pandas
# 실행이 안되면 커널을 다시시작
import pandas as pd
# 딕셔너리 자료를 data 객체에 저장
data = {'name': ['Mark', 'Jane', 'Chris', 'Ryan'],
        'age': [33, 32, 44, 42],
        'score': [91.3, 83.4, 77.5, 87.7]}
# DataFrame() 함수로 data 객체를 데이터프레임으로 만들어 df 객체에 저장
df = pd.DataFrame(data)
print(df)

# 합계
print(df.sum())

# df → DataFrame 객체
# .mean() → 평균 계산
# numeric_only=True → 숫자 데이터만 사용
print(df.mean(numeric_only=True))

# 데이터 선택하기
print(df.age)
print(df['age'])

import re, os
os.chdir(r'D:\wi\lab\do-it-py\p05')

# 판다스로 CSV 파일 읽기
# read_csv() → CSV 파일 읽기
# thousands=','
# → 1,000, 25,300 같은 값을 숫자로 변환
df = pd.read_csv('apt2308.csv', thousands=',')
# df = pd.read_csv('apt2308.csv', encoding='utf8', thousands=',')
# df = pd.read_csv('apt2308.csv', encoding='utf-8', thousands=',')

# 26509개의 자료가 들어있다.
print(len(df))

# 데이터프레임 살펴보기
# 처음 5개 행만 출력
print(df.head())

# 마지막 5개 행만 출력
print(df.tail())

# 열 전체 자료 출력하기
print(df['시군구'])

# 조건별로 출력하기
# 전용면적이 80을 넘으면 True, 아니면 False
print(df['전용면적'] > 80)

# 전용면적이 80을 넘는 데이터프레임만 출력
print(df[df['전용면적'] > 80])

# 전용면적이 80m²을 넘는 아파트 단지명 출력
print(df['단지명'][df['전용면적'] > 80])

# 전용면적이 130m²가 넘고 거래금액이 3억 원 미만인 아파트 단지명 출력
print(df['단지명'][(df['전용면적'] > 130) & (df['거래금액'] < 30000)])

# 전용면적이 130m²가 넘거나 거래금액이 3억 원 미만인 아파트 단지명 출력
print(df['단지명'][(df['전용면적'] > 130) | (df['거래금액'] < 30000)])

# 원하는 자료만 살펴보기
# df.loc[행선택, 열선택]
# loc는 label-based location indexer

# '단지명'과 '거래금액'만 10개 출력
# :10 -> 0~10행까지 선택
# ['단지명', '거래금액'] -> 두 컬럼만 선택
print(df.loc[:10, ['단지명', '거래금액']])

# 10억 원을 초과하는 가격으로 거래된 아파트
print(df.loc[:, ['단지명', '거래금액']][df['거래금액'] > 100000])

# 새로운 값 추가하기
# df['새로운열이름] = 값

# 전용면적 대비 거래금액을 '단가'라는 이름으로 저장
df['단가'] = df['거래금액'] / df['전용면적']

print(df.loc[:10, ('거래금액', '전용면적', '단가')])

# 데이터 정렬
# df.sort_values(by='열이름') -> 오름차순
# df.sort_values(by='열이름', ascending=False) -> 내림차순

print(df.sort_values(by='거래금액').loc[:, ('거래금액', '시군구')])

print(df.sort_values(by='거래금액', ascending=False).loc[:, ('거래금액', '시군구')])

# 4억이 넘는 집만 먼저 추출
# 전용면적 기준으로 오름차순 정렬
# 정렬한 데이터프레임에서 ('거래금액', '전용면적', '시군구') 정보만 추출

print(df[df['거래금액'] > 40000].sort_values(by='전용면적').loc[:, ('거래금액', '전용면적', '시군구')])

# 문자열 다루기
# df['검색할열'].str.contains('찾는문자열')

# '시군구'에서 '강릉'을 포함한 거래는 True 반환, 없다면 False
print(df['시군구'].str.contains('강릉'))

print(df[df['시군구'].str.contains('강릉')])

dfF = df[df['시군구'].str.contains('강릉')]
# 거래금액 평균은 2억 1천만 원이다.
print(dfF['거래금액'].mean())