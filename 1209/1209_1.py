import pandas as pd
import numpy as np

df = pd.read_csv('project/data/14_hydraulic.csv',
                 encoding = 'UTF-8')
# print(df.columns)
# pd.crosstab(df['냉각기상태'], df['운전부하'])
# df.info()
# print(pd.crosstab(df['result'], df['운전부하']))
"""
pd.crosstab(df[행], df[열])
pd.crosstab(df[행1, 행2], df[열]) 도 가능 행1이 큰 카테고리 밑에 행2 그리고 열
pd.crosstab(df[행], df[열1, 열2]) 도 가능 열1이 큰 카테고리 밑에 열2 그리고 행


pd.crosstab(df[행], df[열], normalize = 'index') 각 세부행에 대한 비율
pd.crosstab(df[행], df[열], normalize = 'column') 각 열에 대한 비율
"""

df_qc = pd.read_csv('project/data/14_hydraulic_qc.csv',
                 encoding = 'UTF-8')
# print(df_qc.shape)
# print(df_qc.columns)
# print(df_qc.groupby(by = ['검사결과'])[['온도']].agg(['mean', 'max', 'std']).round(2))
# 평균온도 평균 냉각 측정수
# print(print(df_qc.groupby(by='검사결과').agg(
#     평균온도=('온도', 'mean'),
#     평균냉각효율=('냉각효율', 'mean'),
#     측정수=('온도', 'count')).round(2)))
print(df.columns)
print(df.groupby(by= '밸브상태')['온도'].agg(['mean', 'std']).round(2))
print(df.groupby(by= '밸브상태')['온도'].std().round(2))
