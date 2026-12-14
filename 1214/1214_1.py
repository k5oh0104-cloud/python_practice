import pandas as pd
import numpy as np

df=pd.read_csv('project/data/16_diecasting.csv', encoding='utf-8')

# print(df.shape)
# print(df.info())
# cols=['실린더압력','사이클타임','비스킷두께']
# q=df[cols].quantile([0.25, 0.5, 0.75])
# iqr=q.loc[0.75]- q.loc[0.25]
# print(iqr.T)
# quantiles = q.T.copy()
# print(quantiles)
# quantiles.columns = ['Q1', '중앙값', 'Q3']
# print(quantiles)
# quantiles.to_csv('주조사분위수', encoding = 'UTF-8')
"""
결측치 처리   
- 배럴온도, 스크루속도의 결측치를 같은 년도와 설비ID 그룹의 평균으로 대치하세요.  
- 해당 그룹의 평균이 결측인 경우 전체 데이터의 해당 컬럼 중앙값으로 대치하세요.  
- 대치 후 결측치 개수를 확인하세요.
"""
df_eqp = pd.read_csv('project/data/equipment.csv',
                     encoding = 'UTF-8')
df_eqp_orig = df_eqp.copy()
df_eqp['측정일시'] = pd.to_datetime(df_eqp['측정일시'])
df_eqp['연도'] = df_eqp['측정일시'].dt.year
df_eqp_gb1 = df_eqp.groupby(by = ['연도', '설비ID'])[['배럴온도', '스크루속도']].transform('mean')
df_eqp[['배럴온도', '스크루속도']] = df_eqp[['배럴온도', '스크루속도']].fillna(df_eqp_gb1)
df_eqp[['배럴온도', '스크루속도']] = df_eqp[['배럴온도', '스크루속도']].fillna(df_eqp_orig[['배럴온도', '스크루속도']].median())
"""
이상치 처리
- 진동값이 0 미만이거나 100 초과인 데이터는 이상치로 간주합니다.
- 해당 값을 결측치로 변경한 후, 설비ID별 중앙값으로 대치하세요.
"""
df_eqp.loc[(df_eqp['진동값'] < 0) | (df_eqp['진동값'] > 100), '진동값'] = pd.NA
df_eqp_gb2 = df_eqp.groupby(by = '설비ID')['진동값'].transform('median')
df_eqp['진동값'] = df_eqp['진동값'].fillna(df_eqp_gb2)
"""
온도차이 = 배럴 온도에서 설비별 평균 배럴온도를 뺀 값
"""

df_eqp_mean = df_eqp.groupby(by = '설비ID')['배럴온도'].transform('mean')
df_eqp['온도차이'] = df_eqp['배럴온도'] - df_eqp_mean
df_eqp['고온여부'] = (df_eqp['배럴온도'] >= 200).astype(int)
df_eqp['고진동여부'] = (df_eqp['진동값'] >= 50).astype(int)
df_eqp_gb3 = df_eqp.groupby(by = '연도')['고장여부'].sum()
print(df_eqp_gb3)

"""
그룹별 통계 계산
- 연도 및 설비ID별 배럴온도 평균을 계산하세요.
- 설비ID별 고장 건수를 계산하세요.
- 설비별 고장률(%)을 계산하고 소수점 둘째 자리까지 반올림하세요.
"""
df_eqp_temp_mean = df_eqp.groupby(by = ['연도', '설비ID'])['배럴온도'].mean().round(2)
df_eqp_gb4 = df_eqp.groupby(by = '설비ID')['고장여부'].sum()
df_eqp_count = df_eqp.groupby(by = '설비ID')['고장여부'].count()
df_eqp_rate = (df_eqp_gb4/df_eqp_count*100).round(2)

"""
결과 추출
- 고장률이 10% 이상인 설비만 추출하세요.
- 고장률이 높은 순서로 정렬하고 상위 5개를 출력하세요.
"""
val = df_eqp_rate.loc[df_eqp_rate >= 10]
print(f'고장률 10% 이상 설비 :\n{val}')
val_sort = val.sort_values(ascending = False)
print(f'고장률 상위 5개 설비 :\n{val_sort.head()}')