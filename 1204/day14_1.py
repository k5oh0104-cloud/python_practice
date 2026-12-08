import pandas as pd
import numpy as np
df_small = pd.read_csv('project/data/13_diecasting_shot.csv', encoding='UTF-8')
# print(df_small.shape)
# print(df_small.columns.tolist())
# print(df_small.columns[[1,5,7]].tolist())
# first = df_small.loc[:9, ['설비ID', '비스킷두께', '품질등급']]
# print(first)
# last = df_small.iloc[-5:]
# num = df_small.iloc[:5]['샷'].tolist()
# end = df_small.iloc[-5:]['샷'].tolist()
# print(last)
# print(num)
# print(end)

# cond = df_small['비스킷두께'] >= 16
# print(df_small[cond].head())
# print(df_small['비스킷두께'].value_counts())
print(len(df_small['비스킷두께'])) #결측치와 무관하게 전체 길이
print(df_small['비스킷두께'].count()) #결측치 제외 길이 
# print(df_small.info())
# t1 = (df_small['비스킷두께'] >= 16).sum()
# t2 = (df_small['비스킷두께'] < 16).sum()
# print(t1 + t2, len(df_small['비스킷두께'])) # 결측치 확인

# t3 = df_small[((df_small['비스킷두께'] >= 16) & (df_small['사이클타임']>=25))]
# print(t3)
# t4 = df_small[((df_small['비스킷두께'] >= 16) | (df_small['사이클타임']>=25))]
# print(t4)
# df = df_small.drop(columns = ['비스킷두께', '품질등급'])
# print(df)

# t5 = (df_small['품질등급'].isin(['불량','주의'])).sum()
# print(t5)
# t6 = df_small[df_small['설비ID'].isin(['DIE-A-01','DIE-B-01','DIE-B-03'])][['사이클타임','비스킷두께']]
# print(t6, t6.dropna())
# t7 = df_small[df_small['사이클타임'].between(16,20.7)][['사이클타임']]
# print(t7)
# t8 = df_small[df_small['설비ID'].str.contains('A')][['사이클타임']]
# print(t8)
# t9 = df_small[df_small['설비ID']=='DIE-A-01'][['사이클타임']]
# print(t9)
