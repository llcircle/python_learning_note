import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split,GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
# 1.数据加载
iris=load_iris()
# 2.数据集基本处理
train_x, test_x, train_y, test_y = train_test_split(iris.data, iris.target, test_size=0.2, random_state=22)
# 3.特征工程 - 特征预处理
transfer = StandardScaler()
train_x = transfer.fit_transform(train_x)
test_x = transfer.transform(test_x)
# 4.机器学习 - KNN
estimator = KNeighborsClassifier(n_neighbors=5)
#交叉验证不能提高模型的准确度，只是为了让被评估模型更加可信
#网格搜索可以找到最优参数，提高模型的准确度
param_grid = {"n_neighbors": [1, 3, 5, 7]}
estimator = GridSearchCV(estimator, param_grid, cv=5)
#模型训练
estimator.fit(train_x, train_y)

# 5.模型评估
y_predict = estimator.predict(test_x)
print("预测值为：\n", y_predict)
print("比对真实值和预测值：\n", y_predict==test_y)
#准确率
score = estimator.score(test_x, test_y)
print("准确率为：\n", score)

# 6.查看交叉验证网格搜索一些属性
print("在交叉验证中，得到的最好结果是：\n", estimator.best_score_)
print("最好的模型是：\n", estimator.best_estimator_)
print("最优模型的具体参数是：\n", estimator.best_estimator_.get_params())
print("交叉验证的结果：\n", estimator.cv_results_)

