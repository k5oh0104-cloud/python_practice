import pandas as pd
import numpy as np

df = pd.DataFrame({
    'sensor_id': ['S1', 'S1', 'S1', 'S2', 'S2', 'S2'],
    'temperature': [25.0, 26.0, np.nan, 24.0, 100.0, 25.0],
    'pressure': [100, 102, 101, 98, np.nan, 99],
    'vibration': [0.2, 0.3, 0.2, 0.4, 5.0, 0.3]
})

"""1. 데이터 행과 열의 개수"""
print('행의 개수 :', df.shape[0])
print('열의 개수 :', df.shape[1])

"""2. 결측치 개수"""
print('열별 결측치 개수 :\n', df.isna().sum())
print('전체 결측치 개수 :', df.isna().sum().sum())

"""3. temperature 열 평균"""
print('temperature 평균 :', df['temperature'].mean())

"""4. 센서별 pressure 평균"""
df_gb = df.groupby('sensor_id')['pressure'].mean()
print('센서별 pressure 평균 :\n', df_gb)

"""
1. temperature의 결측치를 해당 열의 중앙값으로 대체하시오.
2. pressure의 결측치를 해당 열의 평균으로 대체하시오.
3. vibration 값이 1.0보다 큰 행만 추출하시오.
4. temperature가 30도 이상인 행의 sensor_id, temperature 열만 출력하시오.
5. 센서별 온도 평균을 구하시오.
6. temperature, pressure, vibration 열의 결측치 개수를 각각 구하시오.
"""

"""1. temperature 결측치 중앙값으로 대체"""
df['temperature'] = df['temperature'].fillna(df['temperature'].median())

"""2. pressure 결측치 평균값으로 대체"""
df['pressure'] = df['pressure'].fillna(df['pressure'].mean())

"""3. vibration 값이 1.0보다 큰 행 추출"""
print(df[df['vibration'] > 1.0])

"""4. temperature가 30도 이상인 행의 특정 열 출력"""
print(df.loc[df['temperature'] >= 30, ['sensor_id', 'temperature']])

"""5. 센서별 온도 평균"""
print(df.groupby('sensor_id')['temperature'].mean().round(2))

"""6. 각 열의 결측치 개수"""
print(df[['temperature', 'pressure', 'vibration']].isna().sum())