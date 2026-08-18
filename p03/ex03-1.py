# 파일 입출력 연습하기
# 현재 위치 설정하기
import os
print(os.getcwd())
'''
D:\wi\lab\do-it-py
'''

# 폴더 이동하기
# \를 하나 더 덧붙인다.
os.chdir('D:\\wi\\lab\\do-it-py\\p03')

# r은 row string
os.chdir(r'D:\wi\lab\do-it-py\p03')

# 폴더 안의 파일 확인하기
print(os.listdir())
'''
['a.txt', 'abcde.txt', 'ex03-1.ipynb', 'ex03-1.py', 'ex03-2.ipynb', 'test.txt', '한글파일.txt']
'''

folderFile = os.listdir()
print(type(folderFile))
'''
<class 'list'>
'''

# 파일 열고 닫기
# 파일객체 = open('파일이름', 파일열기모드)
f = open('a.txt', 'w')

# 객체이름을 지정하지 않아도 파일은 열린다.
open('a.txt', 'w')

# a.txt 파일에 abc라는 문자열 쓰기
f = open('a.txt', 'w', encoding='utf-8').write('abc')
print(f)  # 입력한 문자의 개수가 출력된다.
'''
3
'''

f = open('a.txt', 'w')
f.write('나는 오늘 학교에 갔다.')
print(f)
'''
<_io.TextIOWrapper name='a.txt' mode='w' encoding='cp949'>
'''
f.close()

f = open('a.txt', 'r')
print("51:", f.read())
print("52:", f.read())
'''
51: 나는 오늘 학교에 갔다.
52: 
'''

f.seek(0)
print("55:", f.read())
'''
55: 나는 오늘 학교에 갔다.
'''

f.close()

# f = open('b.txt', 'r')

f = open('a.txt', 'r')
diary = f.read()
print(diary)
'''
나는 오늘 학교에 갔다.
'''

print(diary[:5])
'''
나는 오늘
'''
f.close()

# 문장 추가
f = open('a.txt', 'a')
f.write('학교에 가지 않을 날이 올까?')
f.close()

f = open('a.txt', 'r')
print("73:", f.read())
'''
나는 오늘 학교에 갔다.학교에 가지 않을 날이 올까?
'''
f.close()

# with 문으로 파일 입출력
# with open(파일이름, 파일열기모드) as f:
    # f에 수행할 명령
f = open('abcde.txt', 'w')
f.write('I went to school today.')
print(f)
'''
<_io.TextIOWrapper name='abcde.txt' mode='w' encoding='cp949'>
'''
f.close()

with open('test.txt', 'w') as f:
    f.write('오늘 나는 학교에 갔습니다.')
    print(f)
    '''
    <_io.TextIOWrapper name='test.txt' mode='w' encoding='cp949'>
    '''
