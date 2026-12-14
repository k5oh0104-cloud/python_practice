import pandas as pd
import numpy as np

# data = pd.DataFrame({'a' : [10, 20, 30, 12, 21, 35, 25],
#                     'b' : ['b1', 'b2', 'b3', 'b4', 'b5', 'b6', 'b7']})
# data['c'] = data['a'].clip(10, 30)
# print(data)

# data = pd.DataFrame({'a' : [10, 20, 30, 12, 21, 35, 25, 100],
#                     'b' : ['b1', 'b2', 'b3', 'b4', 'b5', 'b6', 'b7', 'b7']})
# data['c'] = data['a'].clip(10, 30)
# print(data['b'].duplicated())

# data = pd.DataFrame({'a' : [10, 20, 30, 12, 21, 35, 25, 100],
#                     'b' : ['b1', 'b2', 'b3', 'b4', 'b5', 'b6', 'b7', 'b7']})
# data['c'] = data['a'].clip(10, 30)
# print(data.drop_duplicates(subset = ['b'], keep = 'first'))
"""
데이터에는 설비별 센서 측정값과 고장 여부가 기록되어 있습니다. 다음 작업을 수행하세요.  
 
작업 1 — 중복 데이터 제거
1. equipment.csv를 읽어와서  
복사본으로 사용한다. 
2. 측정일시를 날짜형으로 변환합니다.
3. 설비ID, 측정일시(연도-월)가 같은 경우 마지막 행만 남깁니다.
4. 제거된 행의 개수를 dup_count에 저장합니다
"""
df_orig = pd.read_csv('project/data/equipment.csv',
                 encoding = 'UTF-8')
df = df_orig.copy()

# df['연월'] = pd.to_datetime(df['측정일시']).dt.to_period('M')

# df_clean = df.drop_duplicates(subset = ['연월', '설비ID'], keep = 'last')
# dup_count = len(df) - len(df_clean)
# print(f'제거된 행의 개수 : {dup_count}')
# a = pd.Series([10, 11, np.nan, np.nan, 12, 15])
# a = a.ffill()
# print(a)
# a = a.bfill()
# print(a)
# a = a.bfill(limit = 1)
# print(a)
"""
결측치 처리

배럴온도는 설비별 중앙값으로 대치합니다.
스크루속도는 설비별 평균으로 대치합니다.
압력은 설비별 시간순 직전 유효값으로 대치합니다.
남은 결측치는 해당 컬럼의 전체 중앙값으로 대치합니다.
"""
df_median = df.groupby(by = '설비ID')['배럴온도'].transform('median')
df_mean = df.groupby(by = '설비ID')['스크루속도'].transform('mean')
df['배럴온도'] = df['배럴온도'].fillna(df_median)
df['스크루속도'] = df['스크루속도'].fillna(df_mean)
df['압력'] = df.groupby(by = [['측정일시', '설비ID']])['압력'].ffill()
# df_eqp_gb2 = df.groupby(
print(df)
# df['배럴온도'] = df['배럴온도'].fillna(df_eqp_gb2)