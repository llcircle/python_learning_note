import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction import DictVectorizer
from sklearn.tree import DecisionTreeClassifier
from sklearn.tree import export_graphviz
# 1.数据准备
titan = pd.read_csv("决策树算法/titanic.csv")
# print(titan.describe())

# 2.数据预处理

#2.1特征值和目标值
x = titan[['Pclass','Age', 'Sex' ]]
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
feature_names = transfer.get_feature_names_out()
# 4.机器学习(决策树)
estimator = DecisionTreeClassifier(max_depth=15)
estimator.fit(x_train, y_train)
# 5.模型评估
# 5.1 准确率
result = estimator.score(x_test, y_test)
print("准确率：", result)

export_graphviz(estimator, out_file="./tree.dot", feature_names=feature_names)
from graphviz import Source

# 读取 .dot 文件
with open('./tree.dot', 'r') as f:
    dot_source = f.read()

# 创建 Source 对象
src = Source(dot_source)

# 渲染图像并保存
src.render('tree', format='png', cleanup=True)  
# format 指定输出格式，cleanup=True 表示渲染后删除中间文件



