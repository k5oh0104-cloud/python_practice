import pandas as pd

df = pd.read_csv('project/data/operation.csv',
                 encoding = 'UTF-8', na_values = {'용광로온도(℃)' : [9999]})
print(df['용광로온도(℃)'].isna().sum())
df[(df['용광로온도(℃)'] >= 1500) & (df['용광로온도(℃)'] <= 1700)] = pd.NA
print(df['용광로온도(℃)'].isna().sum())