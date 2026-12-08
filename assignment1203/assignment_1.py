import numpy as np

days = np.array([1, 2, 3, 4, 5])
produced = np.array([120, 135, 128, 150, 142])
defective = np.array([5, 18, 8, 12, 17])

good = produced - defective
target = good >= 120

print(f'날짜별 양품 생산량: {good}')
print(f'목표 달성 날짜: {days[target]}')
print(f'해당 날짜의 양품 합계: {np.sum(good[target])}')