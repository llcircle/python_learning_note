from sklearn.linear_model import LinearRegression

# 获取数据
x=[[80,86],[82,80],[85,78],[90,90],[86,82],[82,90],[78,80],[92,94]]
y=[[84.2],[80.6],[80.1],[90],[83.2],[87.6],[79.4],[93.4]]
# 创建模型
estimator=LinearRegression()
# 拟合数据
estimator.fit(x,y)
#打印系数
print(estimator.coef_)
#打印结果
print(estimator.predict([[100,80]]))