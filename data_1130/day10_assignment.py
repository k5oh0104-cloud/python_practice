"""
08_press.csv 파일을 읽어서 

numpy 에 ndarray로 담은 후 

자료 저장 차원, 형태(shape), 타입을 출력하시오 
"""
import numpy as np
import csv

def read_csv(name):   
    print(f'{name}를 불러왔습니다.')  
    with open('data_1130/'+name, 'r', encoding = 'UTF-8') as fr:
        reader = csv.reader(fr)
        numpy_store = list(reader)
        rows = list(numpy_store)[1:]
        return rows, numpy_store

def numpy_store_info(data) -> tuple:
    temp = np.array(data)
    dimension_1 = temp.ndim
    shape_1 = temp.shape
    size_1 = np.size(temp)
    return dimension_1, shape_1, size_1

def print_info(dimension,shape,size):
    print(f'{dimension}차원의 자료입니다.')
    print(f'자료의 크기는 {shape[0]}행 {shape[1]}열 입니다.')
    print(f'자료의 갯수는 {size}개 입니다.')
    print(f'자료의 형식은 {type(np.array(data))} 입니다.')

def write_data(name, data):
    with open('data_1130/'+name, 'w', encoding = 'UTF-8') as fw:
        writer = csv.writer(fw)
        writer.writerows(data)
    print(f'{name}에 데이터 기록을 완료했습니다.')
        

file = '08_press.csv'
file_numpy = '08_press_numpy.csv'

data, entire = read_csv(file) # 파일 불러오기
dimension, shape, size = numpy_store_info(data) # 넘파이 형식 변환 및 정보 저장
print_info(dimension,shape,size) #넘파이 정보 출력
dimension, shape, size = numpy_store_info(data) #해당 데이터 저장
write_data(file_numpy, entire)


