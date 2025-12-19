import pandas as pd
import numpy as np

score=np.random.randint(40,100,(10,5))
score_df=pd.DataFrame(score)
print(score_df)
subjects=["chinese","math","english","physics","PE"]
stu=["student"+str(i)for i in range(score_df.shape[0])]
data=pd.DataFrame(score,columns=subjects,index=stu)
stu=["student_"+str(i)for i in range(score_df.shape[0])]
data.index=stu
print(data)
#reset_index()重置索引
print(data.reset_index())
print(data.reset_index(drop=True))#若加了，则删除上一次索引

#以某列值为新的索引
df=pd.DataFrame({'month':[1,2,3,4],
                 'year':[12,13,14,15],
                 "sale":[11,22,33,44]})#用字典创建dataframe
print(df)
print(df.set_index('year'))#以year列值为新的索引
print(df.set_index(["year","month"]))#以year,month两列值为新的索引
