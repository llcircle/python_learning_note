import pandas as pd
from sklearn.preprocessing import MinMaxScaler,StandardScaler
#归一化，受异常点影响较大
def minmax_demo():
    data=pd.read_csv("KNN(K-近邻)算法\day05/2.code\data\dating.txt")
    print(data)
    # 1.实例化一个转换器类
    transfer=MinMaxScaler(feature_range=(3,5))# feature_range=(3,5)表示将数据缩放到3到5之间
    # 2.调用fit_transform
    data_new=transfer.fit_transform(data[['milage','Liters','Consumtime']])
    print("归一化之后的数据为:\n",data_new)
minmax_demo()

#标准化,受异常点影响较小
def stand_demo():
    data=pd.read_csv("KNN(K-近邻)算法\day05/2.code\data\dating.txt")
    print(data)
    # 1.实例化一个转换器类
    transfer=StandardScaler()
    # 2.调用fit_transform
    data_new=transfer.fit_transform(data[['milage','Liters','Consumtime']])
    print("标准化之后的数据为:\n",data_new)
    print("每一列的方差为:\n",transfer.var_)
    print("每一列的均值:\n",transfer.mean_)
stand_demo()
