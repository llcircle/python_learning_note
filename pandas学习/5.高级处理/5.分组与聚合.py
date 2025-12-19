import pandas as pd
import numpy as np
data=pd.read_csv("pandas学习/5.高级处理/test_groupby.csv")
print(data)
#groupby()分组
col=data.groupby(["name"])["english"].mean()
print(col)
col=data.groupby(["name"],as_index=False)["english"].mean()#as_index=False 保留原来的索引
print(col)
#也可以这么使用
col=data["english"].groupby(data["name"]).mean()
print(col)
