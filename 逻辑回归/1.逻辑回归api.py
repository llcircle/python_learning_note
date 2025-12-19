import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, roc_auc_score

# 读取数据
data = pd.read_csv("逻辑回归/test.csv")
# print(data.head())

#数据基本处理
data=data.replace(to_replace="?",value=np.NaN)
data=data.dropna()

#特征工程
x=data.iloc[:,1:-1]
y=data["Class"]

#数据集划分
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=22)

#特征工程
transfer=StandardScaler()
x_train=transfer.fit_transform(x_train)
x_test=transfer.transform(x_test)

#逻辑回归
estimator=LogisticRegression()
estimator.fit(x_train,y_train)

#模型评估
ret=estimator.score(x_test,y_test)
print("准确率是:\n",ret)
y_pre=estimator.predict(x_test)
print("预测值：\n",y_pre)
#精确率，召回率
ret=classification_report(y_test,y_pre,target_names=("良性","恶性"))
print(ret)

#AUC指标计算
y_test=np.where(y_test<3,0,1)
print("auc指标：\n",roc_auc_score(y_test,y_pre))



