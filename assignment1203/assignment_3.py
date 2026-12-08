import numpy as np

temperature = np.array([
    72, 81, 83, 85, 87, 74,
    80, 82, 84, 79, 86, 88
])

times = np.arange(1, temperature.size + 1)

alarm = (temperature[:-2] >= 80) & \
        (temperature[1:-1] >= 80) & \
        (temperature[2:] >= 80)

print(f'경보 발생 측정 번호: {times[2:][alarm]}')
print(f'해당 시점의 온도: {temperature[2:][alarm]}')