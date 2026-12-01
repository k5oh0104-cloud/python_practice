import numpy as np

b = np.array(np.arange(0,11))
print(b)

q1 = np.quantile(b,0.25)
q2 = np.quantile(b,0.5)
q3 = np.quantile(b,0.75)
q4 = np.quantile(b,1.0)

print(q1)
print(q2)
print(q3)
print(q4)

min_data = np.min(b)
max_data = np.max(b)
print('min', min_data)
print('max', max_data)

c = np.array([1, 3, 4, 2, 6, 1, 2, 3, 8, 10])
print(c)

q1 = np.quantile(c,0.25)
q2 = np.quantile(c,0.5)
q3 = np.quantile(c,0.75)
q4 = np.quantile(c,1.0)

print(q1)
print(q2)
print(q3)
print(q4)

min_data = np.min(c)
max_data = np.max(c)
print('min', min_data)
print('max', max_data)

d = np.array([1, 3, 4, 2, 6, 1, 2, 3, 8, 10])
print(d)

p1 = np.percentile(d,25)
p2 = np.percentile(d,50)
p3 = np.percentile(d,75)
p4 = np.percentile(d,100)

print(p1)
print(p2)
print(p3)
print(p4)

min_data = np.min(d)
max_data = np.max(d)
print('min', min_data)
print('max', max_data)




"""
IQR = Q3 - Q1
LOWER = Q1 - 1.5 * IQR
UPPER = Q3 + 1.5 * IQR
"""