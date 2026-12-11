"""
데이터 전처리   
용량로 온도  노내 온도 센서오류 코드 9999 
=> 결측 처리하도록

선철 생산량 또는 선철 si 함량의 결측치가 있는 행을 제거    

용량로 온도가 1300 미만 이거나 1700 초가인 행은 센서 이상치로 보고 제거   

고로명의 앞뒤 공백을 제거하고 

일자를 datetime 형식으로 변환  

월파생 변수를 만든다.
"""

import pandas as pd
import numpy as np

df = pd.read_csv('project/data/operation.csv',
                 encoding = 'UTF-8', na_values = {'용광로온도(℃)' : [9999]})
df = df.dropna(subset = ['선철Si함량(%)', '선철생산량(t)'])
df = df[(df['용광로온도(℃)'] >= 1300) & (df['용광로온도(℃)'] <= 1700)]
df = df.dropna(subset = ['용광로온도(℃)'])
df['고로'] = df['고로'].str.strip()
df['일자'] = df['일자'].str.replace('/','-')
df['일자'] = pd.to_datetime(df['일자'])
df['월'] = df['일자'].dt.month

"""
1. 고로별 평균 선철생산량이 가장 큰 고로명과
   그 평균을 소수점 첫째 자리까지 구하시오.

2. 선철 Si 함량이 0.5 이상인 행을 가지고
   월별 선철생산량 합계가 가장 큰 월과 그 합계를 구하시오.
"""
df_gb = df.groupby(by = '고로')['선철생산량(t)'].mean()
df_max = df_gb.max().round(1)
print(df_gb.idxmax(),df_max)
df_t = df[df['선철Si함량(%)'] >= 0.5]
df_test = df_t.groupby(by = '월')['선철생산량(t)'].sum()
print(df_test.idxmax(), '월', df_test.max())