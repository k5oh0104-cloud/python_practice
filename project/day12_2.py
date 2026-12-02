import numpy as np

data = np.genfromtxt('project/data/11_hydraulic_cooler.csv',
                    delimiter = ',',
                    encoding = 'UTF-8',
                    skip_header=1,
                    usecols = [0,1,3,5])
header = ['cycle', 'oil_temperature', 'cooling_efficiency', 'status']
len_rows = data.shape[0]
len_col = data.shape[1]

for i in range(len_col):
    if np.isnan(data[:,i]).any():
        print(header[i], '열, 결측.')
    else:
        print(header[i],'열 정상.')
#표준화
cyc = data[:,0]
cyc_mean = np.mean(cyc)
cyc_std = np.std(cyc)
cyc_z = (cyc-cyc_mean)/cyc_std
temp = data[:,1]
temp_mean = np.mean(temp)
temp_std = np.std(temp)
temp_z = (temp-temp_mean)/temp_std
eff = data[:,2]
eff_mean = np.mean(eff)
eff_std = np.std(eff)
eff_z = (eff-eff_mean)/eff_std
stat = data[:,3]
stat_mean = np.mean(stat)
stat_std = np.std(stat)
stat_z = (stat-stat_mean)/stat_std

score = np.abs(eff_z) + np.abs(temp_z)

loc = np.argmax(score)
score_sort_idx = np.argsort(score)
top_3_idx = score_sort_idx[-3:][::-1]
top_3 = cyc[top_3_idx]

print(f'최고점수의 위치(시점) : {cyc[loc]}')
print(f'최고점수의 통합점수 : {np.round(score[loc], 2)}')
print(f'상위 3개 점수의 위치(시점) : {top_3}')
print(f'최고점수의 상태 : {np.round(stat[top_3_idx], 2)}')
print(f'이상 상태의 위치 : {cyc[stat == 1]}')

