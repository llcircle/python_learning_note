import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
score=np.random.randint(40,100,(10,5))
score_df=pd.DataFrame(score)
subjects=["chinese","math","english","physics","PE"]
stu=["student"+str(i)for i in range(score_df.shape[0])]
data=pd.DataFrame(score,columns=subjects,index=stu)
print(data)

#综合描述统计discribe
print(data.describe())
#统计运算
temp=data.max(0)#0和1分别代表了行列,自己试一下那个有意义用哪个。
print(temp)
temp=data.idxmax(1)#取最值索引
print(temp)
temp=data.median()
print(temp)

#累计统计函数
#cumsum依次计算前1,2,3,4,n个数的和
data1=data.chinese
print(data)
temp=data1.cumsum()
print(temp)
temp.plot()
#plt.show()

#自定义运算
temp=data[["chinese","PE"]].apply(lambda x:x.max()-x.min(),axis=0)
print(temp)
temp=data[["chinese","PE"]].apply(lambda x:x.max()-x.min(),axis=1)
print(temp)
