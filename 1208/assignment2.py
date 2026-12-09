"""
과제 1번에서 사용한 데이터를 이용하여 다음을 작성하시오. 

온도를 기준으로 내림차순 정렬한 뒤 상위 3개 행을 출력하시오. 
불량수가 가장 많은 설비의 ID를 구하시
온도가 가장 높은 행을 제외한 나머지 데이터의 평균 압력을 구하시오
"""
import pandas as pd
df = pd.DataFrame({
    '설비ID': ['DIE-101', 'DIE-102', 'MOL-101',
             'DIE-103', 'MOL-102', 'DIE-104'],
    '온도': [35, 42, 38, 120, 45, 39],
    '압력': [100, 110, 105, 130, 115, 108],
    '불량수': [0, 2, 1, 5, 3, 0]
})
df_sort = df.sort_values(by = '온도', ascending = False)
print(f'온도 기준 내림차순 상위 3개 행 : \n{df_sort.head(3)}')
df_sort_ng = df.sort_values(by = '불량수', ascending = False)
print(f'가장 불량이 많은 설비 ID : {df_sort_ng.head(1)['설비ID']}')
print(f'최고 온도를 제외한 온도의 평균 : {df_sort.tail(5)['온도'].mean()}')