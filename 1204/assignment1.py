"""
data/12_metro_compressor.csv 의 자료를 읽어서  

자료가 index 범위 및 자료의 갯수를  구하고, 각 컬럼의 자료의 타입 및 결측치 여부를 확인한다.
"""

import pandas as pd

data = pd.read_csv('project/data/12_metro_compressor.csv')
columns = data.columns.tolist()
# print(data.info()) #이 코드로 쉽게 할 수 있으나 자료를 직접 추출. 

sh = data.shape
print(f'index범위 : {data.index.min()} - {data.index.max()}')
print(f'자료의 개수 : {data.size}개, 행{sh[0]}개, 열 {sh[1]}개')
for i in columns:
    print(f'컬럼 이름 : {i}, 컬럼 타입 : {data[i].dtype}, 결측치 : {data[i].isna().sum()}개')
