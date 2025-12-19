import pandas as pd
import numpy as np

#Series创建
#通过numpy数组创建
series=pd.Series(np.arange(9))#Series一定要大写哦
print(series)
#通过键-值创建
series=pd.Series([1,3,5,7],index=[2,4,6,8])
print(series)
#通过字典创建
series=pd.Series({'rad':1,'green':2})
print(series)

#Series属性
print(series.index)
print(series.values)
print(series[1])#这种方法已经不推荐了
print(series.iloc[1])#这种方法推荐