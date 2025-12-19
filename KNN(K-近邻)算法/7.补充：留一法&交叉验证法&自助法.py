from sklearn.model_selection import LeaveOneOut,KFold,StratifiedKFold
import numpy as np
data=[1,2,3,4]
loo=LeaveOneOut()
#留一法，每次只取一个样本作为测试集，其余作为训练集，用于小数据集
for train,test in loo.split(data):
    print("train:",train,"test:",test)

#交叉验证法，将数据集分成k份，每次取其中一份作为测试集，其余作为训练集，用于大数据集
#kfold,stratifiedkfold
X=np.array([[1,2,3,4],[11,12,13,14],
            [21,22,23,24],[31,32,33,34],
            [41,42,43,44],[51,52,53,54],
            [61,62,63,64],[71,72,73,74]])
y=np.array([1,1,0,0,1,1,0,0])
kf=KFold(n_splits=4,shuffle=False)
sf=StratifiedKFold(n_splits=4,shuffle=False)
for train,test in kf.split(X,y):
    print("train:",train,"test:",test)
  
for train1,test1 in sf.split(X,y):
    print("train:",train1,"test:",test1)

