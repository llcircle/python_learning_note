import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction import DictVectorizer
from sklearn.tree import DecisionTreeClassifier
# 1.数据准备
titan = pd.read_csv("决策树算法/titanic.csv")
# print(titan.describe())

# 2.数据预处理

#2.1特征值和目标值
x = titan[['Pclass', 'Sex', 'Age']]
# print(x.head())
y= titan['Survived']
# print(y.head())

# 2.2 缺失值处理
x.loc[:, 'Age'] = x['Age'].fillna(x['Age'].mean())
# print(x.head())                             

# 2.3 数据集划分
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=2)
x_train = x_train.to_dict(orient='records')
# print(x_train)
x_test = x_test.to_dict(orient='records')

# 3.特征工程
transfer= DictVectorizer()
x_train = transfer.fit_transform(x_train)
x_test = transfer.transform(x_test)

# 4.机器学习(决策树)
estimator = DecisionTreeClassifier(max_depth=8)
estimator.fit(x_train, y_train)
# 5.模型评估
# 5.1 准确率
result = estimator.score(x_test, y_test)
print("准确率：", result)


