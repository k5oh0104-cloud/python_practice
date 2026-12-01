import numpy as np


a = np.loadtxt('data_1130/10_mct_tool.csv',
           delimiter = ',',
           encoding = 'UTF-8',
           skiprows = 1,)
rpm = a[:, 4]
rpm1 = np.mean(rpm)
print("rpm",rpm1)
print("standard deviation",np.std(rpm))
print(np.min(rpm))
print(np.max(rpm))

b = np.genfromtxt('data_1130/11_hydraulic_cooler.csv',
                   delimiter = ',',
                    skip_header=1,
                    usecols = 2)
print(b)
result = np.isnan(b)
print(result)
print(result.sum())
result = np.mean(b)
print(result)
result = np.nanmean(b)
print(result)