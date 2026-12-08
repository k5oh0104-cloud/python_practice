"""
1번에서의 자료에서 가동상태에 따른 자료의 갯수를 확인하고 

가동상태에 따른 압축압력, 배출압력, 저장압력, 오일온도의 평균과 중앙값, 최대값, 최소값을 구한다. 

(각 자료는 소수점 2자리로 표현한다)
"""

import pandas as pd

data = pd.read_csv('project/data/12_metro_compressor.csv')
list = data.columns[1:5].tolist()
print(f'가동, {data[data['가동상태'] == '가동'].shape[0]}개')
for i in list:
    print(f'가동상태 = 가동')
    pressure = data[data['가동상태'] == '가동'][i]
    print(f'======={i}=======')
    print(f'{i}의 개수 : {pressure.value_counts().sum()}')
    print(f'{i}의 평균 : {pressure.mean():.2f}')
    print(f'{i}의 중앙값 : {pressure.median():.2f}')
    print(f'{i}의 최대값 : {pressure.max():.2f}')
    print(f'{i}의 최소값 : {pressure.min():.2f}')
    print("")
print(f'정지, {data[data['가동상태'] == '정지'].shape[0]}개')

for i in list:
    print(f'가동상태 = 정지')
    pressure = data[data['가동상태'] == '정지'][i]
    print(f'======={i}=======')
    print(f'{i}의 개수 : {pressure.value_counts().sum()}')
    print(f'{i}의 평균 : {pressure.mean():.2f}')
    print(f'{i}의 중앙값 : {pressure.median():.2f}')
    print(f'{i}의 최대값 : {pressure.max():.2f}')
    print(f'{i}의 최소값 : {pressure.min():.2f}')
    print("")