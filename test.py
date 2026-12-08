"""실습 1. 파이프라인 통합하기

앞 시간의 읽기 · 값 검증 · 통계 계산을 하나의 함수로 통합한다.
파일명을 받아 결과 딕셔너리를 반환하는 도구로 완성하기.

목표
함수 하나의 호출로 전체 분석이 끝나는 구조 만들기

단계
1. 파일명과 함께 볼 칸 번호·정상 범위를 받는 함수를 정의

2. 함수 안에서 파일을 열어 첫 줄을 뺀 데이터 행을 읽기

3. 만약 파일이 없다면 안내 후 없음을 뜻하는 값을 돌려주기

4. 각 줄에서 지정한 칸을 숫자로 변환하고
   실패하거나 범위 밖이면 건너뛰기

5. 전체·유효·제외 행 수와 제외 사유(skipped)를
   딕셔너리로 묶기

6. 유효 값이 하나라도 있다면
   평균·최댓값·최솟값을 추가해 반환

예상 결과
한 번의 호출로 전체·유효·제외·통계를 반환

"""
import numpy as np






"""
실습 2. 견고성 점검하기

정상·불량·없는 파일을 차례로 넣어 견고성을 확인한다.
정상·오류·없는 파일을 순서대로 처리하고 중단 여부를 확인하기.

목표
없거나 잘못된 입력도 건너뛰며 다음 파일을 처리하는지 확인

단계
1. 정상 파일·품질문제가 섞인 파일·존재하지 않는 파일을
   목록으로 준비

2. 없는 파일을 목록 가운데에 배치

3. 목록을 하나씩 돌며 통합 함수를 호출

4. 만약 돌려받은 값이 없음을 뜻하는 값이라면
   출력하지 않고 다음으로 넘어가기

5. 값이 있다면 파일 이름과 함께 결과를 출력

6. 없는 파일 뒤의 파일까지 모두 처리됐는지 확인

예상 결과
없는 파일은 건너뛰고 나머지 두 파일의 결과가 모두 출력

"""
def csvreader(name):
    try:    
        col = int(input('검사할 열의 인덱스를 입력하세요 :\n'))
        lower = int(input('정상범위의 하한값을 입력하세요 :\n'))
        upper = int(input('정상범위의 상한값을 입력하세요 :\n'))
        data = np.genfromtxt('project/data'+name,
                            delimiter = ',',
                            encoding = 'UTF-8',
                            skip_header = 1,
                            usecols = col)
        print(f'{name}의 {col}열을 불러왔습니다.')
        valid = data[(data >= lower)&(data <= upper)]
        error = data[(data < lower)|(data > upper)|
                                (np.isnan(data))]
        final = {}
        final['전체 자료'] = data.size
        final['유효 자료'] = valid.size
        final['무효 자료'] = error.size
        final['제외사유'] = [f'Nan의 개수 : {np.isnan(data).sum()}', 
                            f'범위 밖의 수 : {data[(data < lower)|(data > upper)].size}']
        if valid.size > 0:
               final['유효자료의 평균'] = round(np.mean(valid),2)
               final['유효자료의 최대값'] = round(np.max(valid),2)
               final['유효자료의 최소값'] = round(np.min(valid),2)
        print(final)
        return(final)
    except FileNotFoundError as e:
                print("파일이 없습니다.")
                header = []
                data = np.array([])

def filecheck(name):
    try:    
        data = np.genfromtxt('project/data/'+name,
                            delimiter = ',',
                            encoding = 'UTF-8',
                            skip_header = 1,)
        print(f'{name}을/를 불러왔습니다.')
        data = csvreader(name)
    except FileNotFoundError as e:
                print("파일이 없습니다.")
                header = []
                data = np.array([])

             
file_list = ['08_press.csv', '12_metro_compressor.csv',
             '02_press.csv', '01_press.csv', '11_hydraulic_cooler.csv']
for i in file_list:
       data = filecheck(i)