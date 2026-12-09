import numpy as np
import pandas as pd

# log = pd.read_csv('project/data/13_diecasting_shot.csv')

# master = pd.read_csv('project/data/13_diecasting_master.csv')

# set(log.columns).intersection(set(master))

# joined = log.merge(master, how='left', on='설비ID')
# print(joined.shape)

# d1 = joined['라인'].isnull().sum()
# print(joined['라인'])
# d2 = len(joined[joined['라인'].isnull()])
# joined_na = joined[(joined['라인'].notna())]
# print(joined_na.shape)

# joined1 = joined_na[joined_na['품질등급'] != '양품']
# print(joined1.shape, joined1)
# joined_sort = joined1.sort_values(by = ['비스킷두께'], ascending = False)
# joined_sort1 = joined_sort[['샷', '설비ID', '라인', '비스킷두께', '품질등급']].head(5)
# print(joined_sort1)

df = pd.read_csv('project/data/13_diecasting_master.csv',
                 encoding = 'UTF-8')
df_shot = pd.read_csv('project/data/13_diecasting_shot.csv',
                 encoding = 'UTF-8')

# column_list = df_shot['품질등급'].unique()
# for i in column_list:
#     print(f'{i}의 개수 : {(df_shot['품질등급'] == i).sum()}')

# use_df = pd.DataFrame([
#     ['홍길동', 20, 'a'],
#     ['김하나', 12, 'b'],
#     ['박한솔', 25, 'a'],
#     ['aaa', 10, np.nan]
# ], columns=['name', 'age', 'dept'])

# print(use_df.value_counts(normalize = True))
# print(use_df['dept'].value_counts(dropna=True))

df_hydr = pd.read_csv('project/data/14_hydraulic.csv',
                      encoding = 'UTF-8')

v_count = df_hydr['밸브상태'].value_counts()
v_count_norm = df_hydr['밸브상태'].value_counts(normalize = True).round(3)
r_count = df_hydr['운전부하'].value_counts()
r_count_norm = df_hydr['운전부하'].value_counts(normalize = True).round(3)
v_count_max = v_count.max()
r_count_max = r_count.max()

# print(v_count)
# print(v_count_norm)

# print(r_count)
# print(r_count_norm)
# print(f'최대값은{v_count[v_count == v_count.max()]}')
# print(f'최대값은{r_count[r_count == r_count.max()]}')
# print(f'최소값은{v_count[v_count == v_count.min()]}')
# print(f'최소값은{r_count[r_count == r_count.min()]}')

"""
max와 idxmax 사용 
"""

# v_max = pd.DataFrame(v_count)
# v_max_count = v_max.max()
# # print('max count', v_max_count)
# v_idx_max = v_max.idxmax()
# # print('idx_max', v_idx_max)
# jumsu_df=pd.DataFrame({'점수':[10,100,80,60,90]})
# jumsu_df.max()
# jumsu_df.idxmax()
"""
두개가 같은 값일 경우 고부하60 저부하60 이지만 고부하60 만 출력함
"""
# r_count_max = r_count.max()
# print(r_count_max)
# r_count_idx_max = r_count.idxmax()
# print(r_count_idx_max)

# df_qc = pd.read_csv('project/data/14_hydraulic_qc.csv',
#                     encoding = 'UTF-8')

# df_qc_columns = df_qc.columns.tolist()
# df_qc_size = df_qc.size
# print(df_qc_columns, df_qc_size, df_qc.shape)
# print(df_qc['검사결과'].value_counts())
# print(df_qc['검사결과'].value_counts(normalize = True).round(3))
# print(f'검사결과 중 불합격의 비율은{df_qc['검사결과'].value_counts(normalize = True).round(3).min()*100}% 입니다.')

df_h = pd.read_csv('project/data/14_hydraulic.csv',
                    encoding = 'UTF-8')


# df_cut = pd.cut(df_h['진동'], bins = [0, 0.6, 0.7, 10], labels = ['약함', '보통', '강함'])
# print(df_cut)
# df_conc = pd.concat([df_h['진동'], df_cut.rename('진동구간')], axis = 1)
# print(df_conc)
# print(df_cut.value_counts())
# print(df_conc[df_conc['진동'] == df_h['진동'].min()])
# print(df_conc[df_conc['진동'] == df_h['진동'].max()])

# df_hydr['운전부하']
# df_h_mean = df_hydr[df_hydr['운전부하'] == '고부하']['운전부하']
# print(df_h_mean)
# d1 = df_hydr.loc[df_hydr['운전부하'] == '고부하', ['온도', '운전부하']]
# print(d1)
# d2 = df_hydr.loc[df_hydr['운전부하'] == '저부하', ['온도', '운전부하']]
# print(d2)
# d3 = df_hydr.loc[df_hydr['운전부하'] == '고부하', ['온도']].mean().round(2)
# print(d3)
# d4 = df_hydr.loc[df_hydr['운전부하'] == '저부하', ['온도']].mean().round(2)
# print(d4)

"""
df.groupby(by = '기준이 되는 열')['계산하고 싶은 열']

ex)
df.groupby(by = '운전부하')['온도].mean()
"""
# cool_unique = df_hydr['냉각기상태'].unique()
# data = df_hydr.groupby(by = '냉각기상태')['온도'].mean()
# data_max = df_hydr.groupby(by = '냉각기상태')['온도'].max()
# data_min = df_hydr.groupby(by = '냉각기상태')['온도'].min()

# for i in cool_unique:
#     print(f'=====냉각기 상태 : {i}=====')
#     print(f'평균 : {data.loc[i].round(2)}')
#     print(f'최대값 :{data_max.loc[i].round(2)}')
#     print(f'최소값{data_min.loc[i].round(2)}')
#     print(f'차이 :{(data_max.loc[i]-data_min.loc[i]).round(2)}\n')

# print(df_hydr['온도'].max()-df_hydr['온도'].min())
"""
기준이 여러개라면 df.groupby(by = ['열1','열2'][계산하고 싶은 열])
ex)
df.groupby('냉각기상태')['온도'].mean()
df['냉각기상태','온도'].groupby('냉각기상태').mean()
"""

# pr1 = df_hydr.groupby('냉각기상태')[['온도', '압력']].mean()
# print(pr1)
# pr2 = df_hydr[['냉각기상태','온도','압력']].groupby('냉각기상태').mean()
# print(pr2)

"""
냉각기 상태별 밸브상태별 평균온도 최대온도 최소온도를 구하라 

df.groupby(by = ['냉각기상태', '밸브상태'])['온도'].mean()
df.groupby(by = ['냉각기상태', '밸브상태'])['온도'].max()
df.groupby(by = ['냉각기상태', '밸브상태'])['온도'].min()

로 계산할것이다. 그러나 
"""

# print(df_hydr.groupby(by = ['result', '밸브상태'])['온도'].agg(['mean', 'max', 'min']))
print('밸브상태 :',df_hydr['밸브상태'].value_counts())
err = df_hydr[df_hydr['result'] == '고장']
print(len(err))
print(err['밸브상태'].value_counts().sort_values(ascending = False))
pr3 = err[['result','밸브상태']].groupby('result').value_counts().loc['고장']
print(pr3)
pr4 = df_hydr.groupby(by = 'result')['밸브상태'].value_counts(normalize = True).loc['고장']
print(pr4)
pr5 = df_hydr.groupby(by = 'result')['밸브상태'].value_counts()
print(pr5)