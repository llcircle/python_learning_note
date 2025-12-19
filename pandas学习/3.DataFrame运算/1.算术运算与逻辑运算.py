import pandas as pd
import numpy as np
score=np.random.randint(40,100,(10,5))
score_df=pd.DataFrame(score)
subjects=["chinese","math","english","physics","PE"]
stu=["student"+str(i)for i in range(score_df.shape[0])]
data=pd.DataFrame(score,columns=subjects,index=stu)
print(data)

#算数运算
data["chinese"].add(10)
print(data["chinese"].add(10))
print(data["chinese"].sub(10))

#逻辑运算
print(data["chinese"]>60)
print(data[data["chinese"]>60])
print(data[(data["chinese"]>60)&(data["chinese"]<90)])#多个逻辑判断

#逻辑运算函数
temp=data.query("chinese<90 & chinese>60")
print(temp)
temp=data[data["chinese"].isin([60,90,80])]#是否有60,90,80
print(temp)