"""
data/14_hydraulic_qc.csv 의 자료를 읽어서 
진동을 각 bins=[0, 0.6, 0.7, 10] 구간으로 나눈 후 약함, 보통, 강함으로 처리
각 구간별  평균 온도, 평균 진동, 평균 압력을 구하도록 한다. 
"""
import pandas as pd

df = pd.read_csv('project/data/14_hydraulic_qc.csv',
                 encoding = 'UTF-8')

df_cut = pd.cut(df['진동'], bins = [0, 0.6, 0.7, 10],
                 labels = ['약함', '보통', '강함'])
df['진동구간'] = df_cut
print(df)
print(f'온도의 구간별 평균값 :\n {df.groupby(by = ['진동구간'])[['온도', '진동', '압력']].mean().round(2)}')