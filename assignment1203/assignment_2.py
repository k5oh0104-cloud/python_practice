import numpy as np

raw = np.array([
    70, 2, 10, 72, 3, 12, 74, 2, 11,
    76, 4, 14, 78, 3, 13, 80, 2, 12
])

data = raw.reshape(6, 3)
temp = data[-3:, 0]

print(f'정리한 배열의 shape: {data.shape}')
print(f'최근 3회 온도: {temp}')
print(f'최근 3회 평균 온도: {np.mean(temp)}')