import numpy as np

data = np.array([
    [75, 2, 15],
    [82, 2, 15],
    [75, 3.5, 22],
    [68, 4, 25],
    [70, 0, 10],
    [80, 3, 20],
])

temp = data[:,0]
vib = data[:,1]
current = data[:,2]

temp_check = np.where((temp < 70) | (temp > 80),1,0)
vib_check = np.where((vib < 0) | (vib > 3),1,0)
current_check = np.where((current < 10) | (current > 20),1,0)
result = np.sum([temp_check, vib_check, current_check], axis = 0)

adjust = np.where(result > 2, 2, result)
final =np.array([np.count_nonzero(adjust == 0),
           np.count_nonzero(adjust == 1),
           np.count_nonzero(adjust == 2),])
print(adjust)
print(final)
for i in adjust:
    print('시점의 상태 :')
    if i == 0:
        print(i,', 정상')
    elif i == 1:
        print(i,', 주의')
    elif i == 2:
        print(i,', 위험')
print(f'==최종 상태 진단==\n정상 : {final[0]}\n주의 : {final[1]}\n위험 : {final[2]}')
