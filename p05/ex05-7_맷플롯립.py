# 맷플롯립으로 데이터 시각화하기
# 그래프 만들고 출력하기
from matplotlib import pyplot as plt
# import matplotlib.pyplot as plt

x = [1, 4, 9, 16, 25, 36, 49, 64]
plt.plot(x)
plt.show()

# plt.plot(그래프자료, 모양+색)
plt.plot(x, color='r')
plt.show()

print(plt.plot(x, 'ob'))
plt.show()

# 축 이름 지정하기
print(x)

y = [i for i in range(1, 9)]
print(y)

plt.plot(x, y)
plt.xlabel('x')
plt.ylabel('y')
plt.title('matplotlib sample')
plt.plot(x, y)
plt.show()