# CSV 파일 분석하여 실생활에 활용하기
# 외국인 비율이 3%가 넘는 구 정보만 CSV 파일로 저장하기
# CSV형 리스트로 바꾸기
import os, re, usecsv
os.chdir(r'D:\wi\lab\do-it-py\p04')
total = usecsv.opencsv('popSeoul2023.csv')
newPop = usecsv.switch(total)
print(newPop[:4])

# 등록 외국인 비율 계산하기
i = newPop[1]
print("12:", i)

i[3] / (i[2] + i[3]) * 100

foreign = round(i[3] / (i[2] + i[3]) * 100, 1)
print("17:", foreign)

# 각 구의 외국인 비율 출력하기
for i in newPop:
    try:
        foreigner_rate = round(i[3] / (i[2] + i[3]) * 100, 1)
        print("23", i[0], foreigner_rate)
    except:
        pass


# 첫 행 지정하기
new = [['구', '한국인', '외국인', '외국인 비율(%)']]
i = newPop[1]
print("31:", i)

new.append([i[0], i[2], i[3], foreign])
print("34:", new)

# 외국인 비율이 3%를 초과할 때만 출력해 보기
for i in newPop:
    try:
        foreign = round(i[3] / (i[2] + i[3]) * 100, 1)
        if foreign > 3:
            print("41:", [i[0], i[2], i[3], foreign])
    except:
        pass


new = [['구', '한국인', '외국인', '외국인 비율(%)']]
for i in newPop:
    try:
        foreign = round(i[3] / (i[2] + i[3]) * 100, 1)
        if foreign > 3:
            new.append([i[0], i[2], i[3], foreign])
    except:
        pass

# newPop2023.csc 파일로 저장하기
usecsv.writecsv('newPop2023.csv', new)