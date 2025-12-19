import pandas as pd
import numpy as np
data=pd.read_csv("pandas学习/5.高级处理/test.csv")
print(data)

temp=data["chinese"]
print(temp)

#qcut自动分组
qcut=pd.qcut(temp,3)
temp1=qcut.value_counts()
print(temp1)
#也可以用cut传入列表来指定分组区间。
bins=[40,60,80,100]
cut=pd.cut(temp,bins)
temp2=cut.value_counts()
print(temp2)

#One-hot编码(也称为一位有效编码，哑变量矩阵)
temp3=pd.get_dummies(cut,prefix="score")
print(temp3)