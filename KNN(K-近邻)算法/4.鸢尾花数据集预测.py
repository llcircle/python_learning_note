import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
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
estimator.fit(train_x, train_y)

# 5.模型评估
y_predict = estimator.predict(test_x)
print("预测值为：\n", y_predict)
print("比对真实值和预测值：\n", y_predict==test_y)
#准确率
score = estimator.score(test_x, test_y)
print("准确率为：\n", score)
