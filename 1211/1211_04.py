"""
용량로 온도 센서오류 코드 9999 

=> 결측 처리하도록   

선철 생산량 또는 선철 si 함량의 결측치가 있는 행에 자료를 해당 년도 월에 중앙값으로  

용량로 온도가 1500 미만 이거나 1700 초가인 행은  =>  1500~ 1700으로 조정

고로명의 앞뒤 공백을 제거하고 

일자를 datetime 형식으로 변환  

년도와 월 파생 변수를 만든다.   

Q. 고로별 평균 선철생산량이 가장 큰 고로명과 그 평균을 소수점 첫짜리까지 구하시오   

선철 si 함량이 0.5 이상인 행을 가지고 

년도, 월별  선철 생산량 합계가 가장 큰 년도와 월,  그 합계를 구하시오 
"""

import pandas as pd

df = pd.read_csv('project/data/operation.csv',
                 encoding = 'UTF-8', na_values = {'용광로온도(℃)' : [9999]})
df.loc[df['용광로온도(℃)'] < 1500, '용광로온도(℃)'] = 1500
df.loc[df['용광로온도(℃)'] > 1700, '용광로온도(℃)'] = 1700
df['고로'] = df['고로'].str.strip()
df['일자'] = df['일자'].str.replace('/','-')
df['일자'] = pd.to_datetime(df['일자'])
df['월'] = df['일자'].dt.month
df['연도'] = df['일자'].dt.year
df_si = df.groupby(by = ['연도', '월'])[['선철Si함량(%)', '선철생산량(t)']].transform('median')
df[['선철Si함량(%)', '선철생산량(t)']] = df[['선철Si함량(%)', '선철생산량(t)']].fillna(df_si)
"""
1. 고로별 평균 선철생산량이 가장 큰 고로명과
   그 평균을 소수점 첫째 자리까지 구하시오.

2. 선철 Si 함량이 0.5 이상인 행을 가지고
   월별 선철생산량 합계가 가장 큰 월과 그 합계를 구하시오.
"""
df_gb = df.groupby(by = '고로')['선철생산량(t)'].mean()
df_max = df_gb.max().round(1)
print(f'{df_gb.idxmax()}, 최고평균 생산량 : {df_max}t')
df_t = df[df['선철Si함량(%)'] >= 0.5]
df_test = df_t.groupby(by = ['연도', '월'])['선철생산량(t)'].sum()
print(f'{df_test.idxmax()[0]}년 {df_test.idxmax()[1]}월, 총 생산량 : {df_test.max()}t')