import numpy as np
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeRegressor
from sklearn.linear_model import LinearRegression

x=np.array(list(range(1,11))).reshape(-1,1)
y = ([5.56, 5.70, 5.91, 6.40, 6.80, 7.05, 8.90, 8.70, 9.00, 9.05])

m1=DecisionTreeRegressor(max_depth=1)
m2=DecisionTreeRegressor(max_depth=3)
m3=LinearRegression()#设置三组，分别用回归决策树max_depth=1、决策树回归max_depth=3，线性回归

m1.fit(x,y)
m2.fit(x,y)
m3.fit(x,y)

x_test=np.arange(0,10,0.01).reshape(-1,1)
m1_pred=m1.predict(x_test)
m2_pred=m2.predict(x_test)
m3_pred=m3.predict(x_test)

plt.figure(figsize=(10,6),dpi=100)

plt.scatter(x,y,label='data')
plt.plot(x_test,m1_pred,color='red',label='max_depth=1')
plt.plot(x_test,m2_pred,color='green',label='max_depth=3')
plt.plot(x_test,m3_pred,color='blue',label='linear regression')
plt.xlabel("数据")
plt.ylabel("预测值")
plt.legend()
plt.show()