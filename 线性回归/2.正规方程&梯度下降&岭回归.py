#y=kx+b,k为回归系数,b为偏置
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression, SGDRegressor,Ridge,RidgeCV
from sklearn.metrics import mean_squared_error

import pandas as pd
import numpy as np

data_url = "http://lib.stat.cmu.edu/datasets/boston"
raw_df = pd.read_csv(data_url, sep="\s+", skiprows=22, header=None)
data = np.hstack([raw_df.values[::2, :], raw_df.values[1::2, :2]])
target = raw_df.values[1::2, 2]

#使用正规方程
def linear_model():
    #1.获取数据
    #2.数据预处理
    x_train,x_test,y_train,y_test=train_test_split(data,target,test_size=0.2)
    #标准化
    transfer=StandardScaler()
    x_train=transfer.fit_transform(x_train)
    x_test=transfer.fit_transform(x_test)
    #3.模型训练
    estimator=LinearRegression()
    estimator.fit(x_train,y_train)
    
    print("模型的系数为：\n",estimator.coef_)
    print("模型的偏置为：\n",estimator.intercept_)
    #4.模型评估
    y_predict=estimator.predict(x_test)
    print("预测值是:\n", y_predict)
    ret=mean_squared_error(y_test,y_predict)
    print("均方误差为:\n",ret)

#使用梯度下降
def linear_model2():
    #1.获取数据
    #2.数据预处理
    x_train,x_test,y_train,y_test=train_test_split(data,target,test_size=0.2)
    #标准化
    transfer=StandardScaler()
    x_train=transfer.fit_transform(x_train)
    x_test=transfer.fit_transform(x_test)
    #3.模型训练
    estimator=SGDRegressor(max_iter=1000)
    estimator.fit(x_train,y_train)
    
    print("模型的系数为：\n",estimator.coef_)
    print("模型的偏置为：\n",estimator.intercept_)
    #4.模型评估
    y_predict=estimator.predict(x_test)
    print("预测值是:\n", y_predict)
    ret=mean_squared_error(y_test,y_predict)
    print("均方误差为:\n",ret)

def linear_model3():
    #1.获取数据
    #2.数据预处理
    x_train,x_test,y_train,y_test=train_test_split(data,target,test_size=0.2)
    #标准化
    transfer=StandardScaler()
    x_train=transfer.fit_transform(x_train)
    x_test=transfer.fit_transform(x_test)
    #3.模型训练
    # estimator=Ridge(alpha=0.1)
    estimator=RidgeCV(alphas=[0.001,0.01,0.1,1,10,100])
    estimator.fit(x_train,y_train)
    
    print("模型的系数为：\n",estimator.coef_)
    print("模型的偏置为：\n",estimator.intercept_)
    #4.模型评估
    y_predict=estimator.predict(x_test)
    print("预测值是:\n", y_predict)
    ret=mean_squared_error(y_test,y_predict)
    print("均方误差为:\n",ret)

linear_model()
linear_model2()
linear_model3()
