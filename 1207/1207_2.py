import pandas as pd

# use_df=pd.DataFrame({'name':['a1','a2','a3','a4']
#                      ,'age':[10,15,20,21]
#                      ,'addr':['서울','경기','강원','포항']})
# aaa=use_df.copy()[['name','age']]

# aaa=use_df
# print(use_df)
# print(aaa)

# print('----------')

# # aaa['name'][0]='test'
# aaa.loc[0,'name']='hello'

# print(aaa)
# print(use_df)

# df_die = pd.read_csv('project/data/13_diecasting_shot.csv'
#                      ,encoding = 'UTF-8')

# ng = df_die[(df_die['품질등급'] != '양품') & (df_die['비스킷두께'] >= 16)]
# ng_sort = ng.sort_values(by = '비스킷두께', ascending = False)
# print(ng_sort.head(5), '\n', ng['비스킷두께'].isna().sum())

"""
자료 합치기
자료를 합치는 방법에는 크게 3가지 
concat join merge
"""
"""concat"""
df1 = pd.DataFrame({'name' : ['a1', 'a2'], 'age' : [10, 20]})
df2 = pd.DataFrame({'name' : ['hong'], 'age' : [25]})

print(df1)
print(df2)
total_df = pd.concat([df1, df2], axis = 0, ignore_index = True)
print(total_df)


"""merge"""
df1 = pd.DataFrame({'사원' : [1, 2, 3], '이름' : ['홍길동', '김철수', '김하나']})
df2 = pd.DataFrame({'사원' : [1, 2, 3], '급여' : [300, 400, 500]})

merge = pd.merge(df1, df2, on = '사원')
print(merge)

df3 = pd.DataFrame({'사원' : [1, 2, 3], '이름' : ['홍길동', '김철수', '김하나']})
df4 = pd.DataFrame({'사원' : [1, 3, 2], '급여' : [300, 400, 500]})

merge1 = pd.merge(df3, df4, on = '사원', how = 'inner')
print(merge1)

df5 = pd.DataFrame({'사원' : [1, 2, 3, 4], '이름' : ['홍길동', '김철수', '김하나', '김지연']})
df6 = pd.DataFrame({'사원' : [1, 3, 2], '급여' : [300, 400, 500]})

merge1 = pd.merge(df5, df6, on = '사원', how = 'left') # 급여에 대한 값이 없어도 nan으로 출력 
print(merge1)