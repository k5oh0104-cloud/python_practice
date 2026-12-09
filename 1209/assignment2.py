"""
14_hydraulic.csv 파일을 이용하여 pivot_table, crosstab, groupby를 이용하여 각각 구하시오

result, 냉각기 상태, 운전부하에 따른 최대 온도를 구하시오  

조건1 : 소수점 2자리로 표현한다.

조건2: result, 냉각기 상태를 index로 운전부하를 columns으로 처리한다.  

조건3 : 전체 자료의 최대값을 표현하시오(최대값- 전체 최대값이름으로 표현)
"""
import pandas as pd
import numpy as np
df = pd.read_csv('project/data/14_hydraulic.csv',
                 encoding = 'UTF-8')

df_gb = df.groupby(by = ['result', '냉각기상태', '운전부하'])['온도'].max().round(2)
df_unstack = df_gb.unstack(2)
df_max = max([df_unstack['고부하'].max(), df_unstack['저부하'].max()])

print(f'groupby로 구한 최대온도 :\n {df_unstack}\n')
print(f'groupby로 구한 전체 최대온도 : {df_max}\n')

df_pt = pd.pivot_table(df, index = ['result', '냉각기상태'], columns = ['운전부하'],
                       values = '온도', aggfunc = 'max',
                       margins = True, margins_name = '전체 최대값').round(2)
print(f'pivot table로 구한 온도 통계 :\n {df_pt}\n')


df_ct = pd.crosstab(index = [df['result'], df['냉각기상태']], columns = df['운전부하']
            , values = df['온도'], aggfunc = 'max',
            margins = True, margins_name = '전체 최대값').round(2)
print(f'crosstab으로 구한 온도 통계 :\n {df_ct}\n')