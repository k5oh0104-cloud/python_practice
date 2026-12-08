import pandas as pd
import numpy as np

path = 'project/data/12_metro_compressor.csv'

df_compressor = pd.read_csv(path, nrows=40,
                            usecols = ['압축압력', '오일온도', '저장압력'])
print(df_compressor)
print(df_compressor.shape)
a = df_compressor.columns.tolist
print(a)

df_compressor.to_csv('1203/cond_compressor.csv',encoding = 'UTF-8')
# print(df_compressor.head())
# time = df_compressor['측정시각']
# temp = df_compressor['오일온도']
# current = df_compressor['모터전류']
# print(time)
# print(temp)
# print(current)
# print(np.where(np.isnan(df_compressor)[3]))
# print(df_compressor.head())
# print(df_compressor.tail(3))
# print(df_compressor.sample(3))
