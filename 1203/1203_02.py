import pandas as pd
import numpy as np

path = 'project/data/12_metro_digital.csv'

df_metro = pd.read_csv(path,
                       encoding = 'UTF-8')
col_num = len(df_metro.columns.tolist())
rows, cols = df_metro.shape
df_index = df_metro.index
print(f'열의 갯수는 {col_num}개 입니다.')
for i in df_metro.columns.tolist():
    print(f'{i}의 타입은 {df_metro[i].dtype}입니다.')
print(f'전체 행은 {rows}, 전체 열은{cols}입니다.')
print(f'열의 처음 숫자는 {df_index.min()}, 마지막 숫자는 {df_index.max()}입니다.')
print(df_metro.isnull().sum())
