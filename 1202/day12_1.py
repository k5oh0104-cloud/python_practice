import numpy as np
t = np.genfromtxt('1202/11_hydraulic_cooler.csv',
                  delimiter = ',',
                  skip_header = 1,
                  usecols = 1)
ce = np.genfromtxt('1202/11_hydraulic_cooler.csv',
                  delimiter = ',',
                  skip_header = 1,
                  usecols = 3)
data = np.genfromtxt('1202/11_hydraulic_cooler.csv',
                  delimiter = ',',
                  skip_header = 1,
                  usecols = [1,3])

# print(t)
# print(ce)

corr = np.corrcoef(t, ce)

print(corr)

result = np.round(corr[0, 1], 3)
print(f'상관성 {result: .3f}')

## 평균값과 중앙값을 비교했을때 평균값이 더 크므로 IQR사용이 Z-SCORE사용보다 권장되며 
# 
print(np.median(t))
print(np.mean(t))

q1 = np.quantile(t, 0.25)
q3 = np.quantile(t, 0.75)
IQR = q3-q1
lower = q1 - 1.5 * IQR
upper = q3 + 1.5 * IQR

data = t[(t<lower) | (t > upper)]

data1 = np.array([1, 2, 3, 4])
data2 = np.array([10, 20, 30, 40])
data3 = np.stack([data1, data2], axis = 0)
print(data3)