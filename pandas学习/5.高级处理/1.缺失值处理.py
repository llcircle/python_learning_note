import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
data=pd.read_csv("pandas学习\\5.高级处理\\test_none.csv")
print(data)
temp=np.all(pd.notnull(data))
print(temp)
temp=data.dropna()#删除有缺失值的一行
print(temp)
mean=data["PE"].mean()
print(mean)
# data["PE"] = data["PE"].fillna(mean)#用平均值替换缺失值，inplace=True表示替换而不是追加
print(data)
#一列一列很麻烦，需要for循环
for i in data.columns:
    temp=np.any(pd.notnull(data[i]))
    if i=="title":
        continue
    if temp==False:
        print(i)
        continue
    mean=data[i].mean()
    data[i] = data[i].fillna(mean)#用平均值替换缺失值
print(data)

#有时不是NaN,而是？应该如下处理
data1=pd.read_csv("pandas学习/5.高级处理/test_none copy.csv")
print(data1)
data1=data1.replace(to_replace='?',value=np.nan)
print(data1)