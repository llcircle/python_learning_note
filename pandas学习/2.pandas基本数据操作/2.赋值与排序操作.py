import pandas as pd
import numpy as np
score=np.random.randint(40,100,(10,5))
score_df=pd.DataFrame(score)
subjects=["chinese","math","english","physics","PE"]
stu=["student"+str(i)for i in range(score_df.shape[0])]
data=pd.DataFrame(score,columns=subjects,index=stu)
print(data)
#赋值操作
data["chinese"]=1#中括号
print(data)
data.chinese=2#直接使用.赋值
print(data)

#排序
print(data.sort_values(by="math",ascending=True))#ascending=True从小到大
print(data.sort_values(by="math",ascending=False))#ascending=False从大到小

print(data.sort_values(by=["math","english"],ascending=True))#可以双重排序
print(data.sort_values(by=["math","english"],ascending=False))

#Series排序
Series1=data["PE"]
print(Series1.sort_values())
print(Series1.sort_values(ascending=False))
