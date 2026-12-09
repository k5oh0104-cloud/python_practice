import pandas as pd

df_qc = pd.read_csv('project/data/14_hydraulic_qc.csv', encoding='UTF-8')

corr1 = df_qc[['온도', '냉각효율']].corr()
corr2 = df_qc[['온도', '진동']].corr()

print(corr1.iloc[0,1], corr2.iloc[0,1])
print(f'온도와 냉각효율의 상관계수 : {corr1.iloc[0,1]:.6f}')
print(f'온도와 진동의 상관계수 : {corr2.iloc[0,1]:.6f}')