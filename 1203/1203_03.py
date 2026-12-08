import pandas as pd
import numpy as np

path = 'project/data/12_metro_digital.csv'

df_digital = pd.read_csv(path,
                         encoding = 'UTF-8',
                         dtype = {'압축기':str})

df_digital2 = pd.read_csv(path,
                         encoding = 'UTF-8')
# 
# print(df_digital)
# print(df_digital['압축기'])
df_digital['압축기_int'] = df_digital['압축기'].astype(int)

print(f'압축기 자료의 타입은 {df_digital['압축기_int'].dtype}입니다.')
print(f'압축기 자료의 타입은 {df_digital['압축기'].dtype}입니다.')
print(f'압축기 자료의 타입은 {df_digital2['압축기'].dtype}입니다.')