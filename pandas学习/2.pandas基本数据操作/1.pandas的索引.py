import pandas as pd
import numpy as np

score=np.random.randint(40,100,(10,5))
score_df=pd.DataFrame(score)
subjects=["chinese","math","english","physics","PE"]
stu=["student"+str(i)for i in range(score_df.shape[0])]
data=pd.DataFrame(score,columns=subjects,index=stu)
print(data)
#直接索引操作（不同于numpy的先行后列，pandas是先列后行）
print(data["chinese"]["student1"])#必须索引值，不能下标
print(data["chinese"]["student1":"student4"])
#若表格索引，需要loc,而且又变成先行后列了
print(data.loc["student1":"student4","chinese":"english"])
print(data.loc[data.index[0:5],["chinese","english"]])
#若下标索引，需要iloc
print(data.iloc[:4,:3])
print(data.iloc[0:4,data.columns.get_indexer(["chinese","PE"])])
