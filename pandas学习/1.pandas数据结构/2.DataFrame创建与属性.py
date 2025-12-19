import pandas as pd
import numpy as np

Df=pd.DataFrame(np.random.randint(2,3,size=(5,3)))
#print(Df)
score=np.random.randint(40,100,(10,5))
score_df=pd.DataFrame(score)
print(score_df)
subjects=["chinese","math","english","physics","PE"]
stu=["student"+str(i)for i in range(score_df.shape[0])]
data=pd.DataFrame(score,columns=subjects,index=stu)
print(data)

print(data.T)#T还是转置 

print(data.head(5))#head(x)输出前x行

print(data.tail(5))#tail(x)输出后x行


