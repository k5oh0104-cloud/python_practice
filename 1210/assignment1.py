"""년도별, 사출기별  배럴온도, 스크로 속도평균을 구하시오

1 측정시각, 사출기, 배럴온도, 스크로속도
  결측 처리후  배럴온도가 999 => 결측,    -999=> 결측
fillna(0) =>  사출기별 평균의 값으로 보정후에

년도별, 사출기별 배럴온도, 스크로속도 평균을 구하시오
"""
import pandas as pd 
import numpy as np

df_log = pd.read_csv('project/data/15_사출성형_로그.csv',
                      encoding = 'UTF-8',
                      na_values = {'배럴온도': [999],
                                     '스크루속도': [-999]})
print(df_log['배럴온도'])
print('결측치의 개수 :', df_log[['측정시각','사출기','배럴온도', '스크루속도']].isna().sum().sum())
df_log_gb = df_log.groupby(by = ['사출기'])[['배럴온도', '스크루속도']].transform('mean')

df_log['배럴온도'] = df_log['배럴온도'].fillna(df_log_gb['배럴온도'])
df_log['스크루속도'] = df_log['스크루속도'].fillna(df_log_gb['스크루속도'])
print('사출기별 스크루속도 -999, 999 결측치 제외 :\n', df_log)
print('보정 후 결측치 :\n', df_log[['배럴온도', '스크루속도']].isna().sum())
df_year = pd.to_datetime(df_log['측정시각']).dt.year
df_log['측정연도'] = df_year
df_log_result = df_log.groupby(by = ['측정연도','사출기'])[['배럴온도', '스크루속도']].mean()
print('최종결과 :\n', df_log_result)