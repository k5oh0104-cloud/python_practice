"""
온도와 냉각효율에 대한 상관관계를  표현하시오
온도와 진동에 대한 상관관계를 표현하시오
"""
import pandas as pd

df_qc = pd.read_csv('project/data/14_hydraulic_qc.csv',
                     encoding='UTF-8')

corr_temp_eff = df_qc[['온도', '냉각효율']].corr().round(2)
print('온도와 냉각효율의 상관관계')
print(corr_temp_eff)

corr_temp_vib = df_qc[['온도', '진동']].corr().round(2)
print('\n온도와 진동의 상관관계')
print(corr_temp_vib)
print('=====최종결과=====')
print(f'온도와 냉각효율의 상관관계 : {corr_temp_eff.iloc[0,1]}')
print(f'온도와 진동의 상관관계 : {corr_temp_vib.iloc[0,1]}')