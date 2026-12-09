"""
df = pd.DataFrame({

    '설비ID': ['DIE-101', 'DIE-102', 'MOL-101',

             'DIE-103', 'MOL-102', 'DIE-104'],

    '온도': [35, 42, 38, 120, 45, 39],

    '압력': [100, 110, 105, 130, 115, 108],

    '불량수': [0, 2, 1, 5, 3, 0]

})

데이터는 다음과 같다 

설비ID에서 DIE- 문자열을 제거한 결과를 출력하시오. 
 DIE로 시작하는 설비의 개수를 구하시오. 
설비 ID의 마지막 세 자리 숫자를 추출하여 설비번호 열을 생성하시오.
"""
import pandas as pd
df = pd.DataFrame({
    '설비ID': ['DIE-101', 'DIE-102', 'MOL-101',
             'DIE-103', 'MOL-102', 'DIE-104'],
    '온도': [35, 42, 38, 120, 45, 39],
    '압력': [100, 110, 105, 130, 115, 108],
    '불량수': [0, 2, 1, 5, 3, 0]
})
"""
1.설비ID에서 DIE를 제거한 결과
"""

df_die = df.loc[df['설비ID'].str.startswith('DIE')]['설비ID']

for i in df_die.index:
    df_die[i] = df_die[i][4:]
    df.loc[i,'설비ID'] = df_die[i]
print(f'설비ID에서 DIE를 제거한 결과:\n{df}')

"""
2.DIE로 시작하는 설비의 개수
"""
print(f'DIE로 시작하는 설비의 개수 = {len(df_die)}')
"""
3. 설비ID 마지막 세글자를 설비번호라는 열로 생성
"""
d = {}
for i in df.index:
    df.loc[i, '설비번호'] = df.loc[i, '설비ID'][-3:]
print(df)