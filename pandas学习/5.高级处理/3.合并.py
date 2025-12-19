import pandas as pd
import numpy as np
data=pd.read_csv("pandas学习/5.高级处理/test.csv")
print(data)

temp=data["chinese"]
print(temp)

bins=[40,60,80,100]
cut=pd.cut(temp,bins)
temp2=cut.value_counts()
print(temp2)

temp3=pd.get_dummies(cut,prefix="score")
print(temp3)

#concat合并
temp=pd.concat([data,temp3],axis=1)#concat合并几张表格，axis决定按照行合并或列合并
print(temp)

#merge合并(功能丰富一点)
left=pd.DataFrame({'K1':[0,0,1,2],'K2':[0,1,0,1],'A':[10,11,12,13],'B':[20,21,22,23]})
right=pd.DataFrame({'K1':[0,1,1,2],'K2':[0,0,0,0],'C':[30,31,32,33],'D':[40,41,42,43]})
print(left)
print(right)
merge=pd.merge(left,right,on=["K1","K2"])
print(merge)
merge=pd.merge(left,right,on=["K1","K2"],how="outer")
print(merge)
merge=pd.merge(left,right,on=["K1","K2"],how="left")
print(merge)

    
