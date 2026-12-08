import pandas as pd
import numpy as np 
df = pd.read_csv('project/data/13_diecasting_small.csv',
                 encoding = 'UTF-8')
# print(df.columns.tolist())
# print(df.shape)
# print(df.describe())
# print(df.head(3))
# print(df.tail(4))

# print('================')
# ng = df[df['품질등급'] == '불량']

# print(ng)

# # df[['실린더압력', '주조압력', '비스킷두께']]
# df_cond = df[df['품질등급'] == '양품'][['실린더압력', '주조압력', '비스킷두께']]
# print(df_cond)

# ng_caut = df[(df['품질등급'] == '불량') | (df['품질등급'] == '주의')]
# print(ng_caut)

# t1 = df[df['설비ID'].isin(['DIE-A-01','DIE-A-02'])][['실린더압력','주조압력', '품질등급']]
# print(t1)

# t2 = df[df['설비ID'].str.contains('A')][['실린더압력','주조압력', '품질등급']]
# print(t2.count())

# t3 = df[(df['비스킷두께'] >= 16) & (df['사이클타임'] >= 25)]
# print(t3)

df_1 = pd.read_csv('project/data/13_diecasting_shot.csv'
                   , encoding = 'UTF-8')
# t4 = df_1[df_1['비스킷두께'] >= 16][['실린더압력','비스킷두께', '품질등급']]
# print(t4)

# t5 = df_1[(df_1['품질등급'] == '불량')][['설비ID','비스킷두께']]
# print(t5)

# t6 = df_1[df_1['비스킷두께'].between(10, 16)][['설비ID','비스킷두께']]
# print(t6)

# t7 = df_1.loc[:,['실린더압력', '사이클타임', '비스킷두께']]
# print(t7)

# t8 = df_1[['실린더압력', '사이클타임', '비스킷두께']]
# print(t8)

# t9 = df_1[(df_1['품질등급'] == '불량') 
#           | (df_1['품질등급'] == '주의')][['설비ID', '비스킷두께', '품질등급']]
# print(t9)

# condition = ((df_1['품질등급'] == '불량') 
#           | (df_1['품질등급'] == '주의'))

# t10 = df_1.iloc[df_1[condition].index, [1, 5, 7]]
# print(t10)

# print("=================================================")

# t11 = df_1[df_1['품질등급'] == '양품'].sort_values(by = '사이클타임',ascending = True)
# print(t11)

# t12 = df_1.sort_values(by = ['비스킷두께', '사이클타임'], ascending = [False, True])
# print(t12)

# t13 = df_1[df_1['품질등급'] >= '양품'].sort_values(by = '사이클타임', ascending = True)
# print(t13)

df_shot = df_1  
# print(df.head())
# sort_shot = df_shot.sort_values(by = ['주조압력','실린더압력'])
# print(sort_shot)
# sort_small = df.sort_values(by = ['주조압력', '형체력'])
# print(sort_small)
# sort_small_idx = sort_small.sort_index()
# print(sort_small_idx)

df_small = df

# df_eqp = df_small['설비ID']
# print(df_eqp.str.split('-').str[0])
# print(df_eqp.str.split('-').str[1])
# code = df_eqp.str.split('-').str[1] == 'A'
# print(len(df[code]))
# print(((df['설비ID'] == 'DIE-A-01') | (df['설비ID'] == 'DIE-A-02')).sum())

# count = df[df['설비ID'].str.contains('A')]['설비ID']
# print(count)
# b_count = df[df['설비ID'].str.contains('B')]
# print(b_count)
# print(df['설비ID'].unique())
# b_count_1 = df[(df['설비ID'] == 'DIE-B-01') | (df['설비ID'] == 'DIE-B-02')]
# print(b_count_1)
# test = df['설비ID'].str.split('-')
# df['die-code'] = test.str[0]
# df['machine_code'] = test.str[1]
# df['sequence'] = test.str[2]

# cond = df[df['설비ID'].str.contains(r'^DIE-B', regex = True)]['설비ID'] # 정규표현식
# print(cond)
sort_data = df_shot.sort_values(by = '비스킷두께', ascending = False)
print(sort_data.head(5))

result = df_shot.nlargest(5, columns='비스킷두께')
print(result)

print('===============================================')
sort_data1 = df_shot.sort_values(by = '비스킷두께', ascending = True)
print(sort_data1.head(5))
result1 = df_shot.nsmallest(5, columns = '비스킷두께')
print(result1)

test1 = df_shot.sort_values(by = ['주조압력', '사이클타임'],
                            ascending = [False, False]).head(4)
print(test1)
result2 = df_shot.nlargest(4, columns = ['주조압력', '사이클타임']) # nlargest, nsmallest 같은방향이어야함
print(result2) 