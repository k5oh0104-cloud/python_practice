import numpy as np
import os 
def  dp(name):
    here=os.path.dirname(os.path.abspath(__file__))
    print(here)



F=dp('data/11_diecasting_series.csv')

import numpy as np
import os 
def  dp(name):
    here=os.path.dirname(os.path.abspath(__file__))
    for c in (os.path.join('data',name),
              os.path.join(here,'data',name),
              os.path.join(here, '..', 'data', name)):
        if os.path.exists(c):
            return c
    return os.path.join('data', name)


F=dp('11_diecasting_series.csv')
print(F,'aaa')
def col(c):
   return np.genfromtxt(F, encoding='utf-8', delimiter=',', skip_header=1,usecols=c )



cyc=col(0)
ct=col(1)
print('데이터 크기 : ', ct.shape, ct.dtype)
print(' 3개의 사이클 타임', ct[:3])