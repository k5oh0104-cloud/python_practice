"""
14_hydraulic.csv 파일을 이용하여 pivot_table, crosstab, groupby를 이용하여 각각 구하시오

냉각기 상태, 운전부하에 따른 평균 압력을 구하시오 (소수점 2자리)
냉각기 상태, 밸브 상태에 따른 평균 온도를 구하시오 (소수점 2자리)
"""

import pandas as pd

df = pd.read_csv('project/data/14_hydraulic.csv',
                 encoding = 'UTF-8')

df_gb = df.groupby(by = ['냉각기상태', '운전부하'])['압력'].mean().round(2)
print(f'groupby로 구한 평균압력 :\n {df_gb}\n')

df_gb_1 = df.groupby(by = ['냉각기상태', '밸브상태'])['온도'].mean().round(2)
print(f'groupby로 구한 평균온도 :\n {df_gb_1}\n')

df_pt = pd.pivot_table(df, index = '냉각기상태', columns = '운전부하',
                       values = '압력', aggfunc = 'mean').round(2)
print(f'pivot table로 구한 평균압력 :\n {df_pt}\n')

df_pt_1 = pd.pivot_table(df, index = '냉각기상태', columns = '밸브상태',
                       values = '온도', aggfunc = 'mean').round(2)
print(f'pivot table로 구한 평균온도 :\n {df_pt_1}\n')

df_ct = pd.crosstab(index = df['냉각기상태'], columns = df['운전부하']
            , values = df['압력'], aggfunc = 'mean').round(2)
print(f'crosstab으로 구한 평균압력 :\n {df_ct}\n')

df_ct_1 = pd.crosstab(index = df['냉각기상태'], columns = df['밸브상태']
            , values = df['온도'], aggfunc = 'mean').round(2)
print(f'crosstab으로 구한 평균온도 :\n {df_ct_1}\n')