import pandas as pd
import numpy as np


"""
cov(x,y)/(sigma x sigma y)
공분산 

for i in range:
    for j in range:
    
ex ) 5개면 i range = 3까지
    j range 4 까지 

i = 0, j = i+1

"""

qc = pd.read_csv('project/data/14_hydraulic_qc.csv')
# column=qc.select_dtypes(include='number').columns.tolist()
# corr_metrix=qc[column].corr().round(3)
# corr_metrix
# rows = []

# for i in range(len(column)):
#     for j in range(i+1, len(column)):
#         a = column[i]
#         b = column[j]
#         rows.append({'지표1':a, '지표2': b, '상관계수': corr_metrix.loc[a,b]})


# pair_df = pd.DataFrame(rows)
# print(pair_df)

prc_df = pd.read_csv('project/data/15_사출성형_공정.csv'
                     , encoding = 'UTF-8')
log_df = pd.read_csv('project/data/15_사출성형_로그.csv'
                     , encoding = 'UTF-8')

# print(prc_df.shape)
# print(log_df.shape)

prc_nan = prc_df.isna().sum().sum()
log_nan = log_df.isna().sum().sum()

# print(log_df['사출기'].value_counts())
# print(log_df.isna().sum().sum())
# print(log_df[log_df['사출기'].isna()]['사출기'])
print(log_df.info())
print(log_df['불량여부'])

# s = pd.Series([10, None, 20])
# print(s.mean())
# print(s.mean(skipna = False))
# print(s+1)
pd.set_option('display.max_columns', None)
print(prc_df.shape)
print(prc_df.head(3))
print(prc_df.isna().sum().sum())
print(prc_df.info())