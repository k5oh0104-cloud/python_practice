"""
압축압력이 7.0 이상인 자료 를 추출하시오 
모터 전류가 3이상이고 오일온도가 80 이상인 데이터 추출하시오
저장 압력이 9.0 이상인 자료를 추출하시오 
해당 자료를 abnormal_data.csv로 저장하시오 
"""
import pandas as pd

data = pd.read_csv('project/data/12_metro_compressor.csv')

cond1 = data['압축압력'] >= 7.0
cond2 = (data['모터전류'] >= 3) | (data['오일온도'] >= 80)
cond3 = data['저장압력'] >= 9.0

a1 = data[cond1]
a2 = data[cond2]
a3 = data[cond3]

print('압축압력 조건:', a1.shape[0])
print('모터전류 및 오일온도 조건:', a2.shape[0])
print('저장압력 조건:', a3.shape[0])

result = data[cond1 | cond2 | cond3]

result.to_csv('project/data/abnormal_data.csv',
              index=False,
              encoding='UTF-8')