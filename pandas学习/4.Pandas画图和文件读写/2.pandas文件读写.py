import pandas as pd
import numpy as np
#csv
data=pd.read_csv("pandas学习\\4.Pandas画图和文件读写\\test.csv",usecols=["chinese","PE"])
print(data)

#hdf5  支持加密
#data.to_hdf("pandas学习\\4.Pandas画图和文件读写\\test.h5",key="data")
# temp=pd.read_hdf("pandas学习\\4.Pandas画图和文件读写\\test.h5",key="data")
# print(temp)

#JSON
#data.to_json("pandas学习\\4.Pandas画图和文件读写\\test.json",orient='records',lines=True)
temp=pd.read_json("pandas学习\\4.Pandas画图和文件读写\\test.json",orient='records',lines=True)
print(temp)