import numpy as np
import pandas as pd
df=pd.DataFrame([[0.5, 10, 1.2], 
                [0.7, 20, np.nan],
                [np.nan,20, 2.1],
                [np.nan, np.nan, 2.0],
                [np.nan, np.nan, np.nan]
                ], columns=['a', 'b', 'c'])

df_drop = df.dropna(axis = 0)
print(df_drop)
df_drop = df.dropna(axis = 1)
print(df_drop)
df_drop = df.dropna(axis = 0, how = 'any')
print(df_drop)
df_drop = df.dropna(axis = 0, how = 'all')
print(df_drop)
