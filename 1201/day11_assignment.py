"""
11_hydraulic_cooler 자료를 보고 

전체 결측치가 어디에 얼마나 있는지 확인 

각 컬럼의 이상치를 확인하도록 

iqr 

과 min, max, median, mean을 확인하도록 

결측치 있는 자료에 대한 것들도 모두 .. 

각 컬럼에 만약에 이상치가 있으면 

얼마나 있는지 ... 

=> print 리포트 작성!
"""

import numpy as np
import csv
class DataAnalasys:

    def __init__(self,name):
        try:    
            print(f'{name}를 불러왔습니다.')
            self.filename = name  
            with open('1201/'+name, 'r', encoding = 'UTF-8') as fr:
                reader = csv.reader(fr)
                self.header = next(reader)
                self.data = np.array(list(reader))
        except FileNotFoundError as e:
                    print("파일이 없습니다.")
                    self.header = []
                    self.data = np.array([])

    def data_info(self):
            print(f'========자료 정보========')            
            print(f'{self.data.ndim}차원의 자료입니다.')
            print(f'자료의 크기는 {self.data.shape[0]}행 {self.data.shape[1]}열 입니다.')
            print(f'자료의 갯수는 {np.size(self.data)}개 입니다.')
            print(f'자료의 형식은 {type(self.data)} 입니다.')

    def data_stats(self):
        print(f'========자료 통계========')
        total_missing = 0
        for i in range(self.data.shape[1]):
            temp = np.genfromtxt('1201/'+self.filename,
                        delimiter = ',',
                        skip_header=1,
                        usecols = i)
            
            IQR = round(np.nanquantile(temp, 0.75) - np.nanquantile(temp, 0.25), 2)
            temp_min = round(np.nanmin(temp), 2)
            temp_max = round(np.nanmax(temp), 2)
            temp_median = round(np.nanmedian(temp), 2)
            temp_mean = round(np.nanmean(temp), 2)
            print('열',i,self.header[i-1])
            if True in np.isnan(temp): 
                print(f'{i}열에 결측치가 있습니다.')
            LOWER = np.nanquantile(temp, 0.25) - 1.5 * IQR
            UPPER = np.nanquantile(temp, 0.75) + 1.5 * IQR
            outlier = (temp < LOWER) | (temp > UPPER)
            total_missing += np.isnan(temp).sum()
            print(f'IQR = {IQR}')
            print('자료의 min값 =',temp_min)
            print('자료의 max값 =',temp_max)
            print('자료의 median값 =',temp_median)
            print('자료의 mean값 =',temp_mean)
            print(f'결측치 개수 = {np.isnan(temp).sum()}개')
            print(f'결측치 위치: {np.where(np.isnan(temp))[0]}')
            print(f'이상치 개수 = {outlier.sum()}개')
            print(f'이상치 위치 = {np.where(outlier)[0]}')
            print(f'이상치 값 = {temp[outlier]} \n')
        print(f'총 결측치 = {total_missing}개')    

file = '11_hydraulic_cooler.csv'

cooler = DataAnalasys(file)
if cooler.data.size > 0: # 파일이 있어야만 다음 코드 실행
    cooler.data_info()  
    cooler.data_stats()
else:
    print('분석할 데이터가 없습니다.')
print(cooler.data)