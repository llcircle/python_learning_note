#设置中文
from pylab import mpl
mpl.rcParams["font.sans-serif"]=["SimHei"]
mpl.rcParams["axes.unicode_minus"]=False
import seaborn as sns
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
# 加载鸢尾花数据集
iris=load_iris()
# print(iris)

# 数据集属性描述
# print("数据集特征值是：\n", iris.data)
# print("数据集目标值是：\n", iris["target"])
# print("数据集特征值名称是：\n", iris.feature_names)
# print("数据集目标值名称是：\n", iris.target_names)
# print("数据集描述是：\n", iris.DESCR)

# 数据集可视化
iris_d=pd.DataFrame(iris.data,columns=iris.feature_names)
iris_d["target"]=iris.target
# print(iris_d)
def iris_plot(data,col1,col2):
    sns.lmplot(x=col1,y=col2,data=data, hue="target",fit_reg=False)
    plt.title("鸢尾花数据显示")
    plt.show()
# iris_plot(iris_d,"sepal length (cm)","petal width (cm)")

# 数据集划分
X_train,X_test,y_train,y_test=train_test_split(iris.data,iris.target,test_size=0.2,random_state=22)
print("训练集特征值是：\n", X_train)
print("训练集目标值是：\n", y_train)
print("测试集特征值是：\n", X_test)
print("测试集目标值是：\n", y_test)

print("训练集目标值的shape是：\n",y_train.shape)
print("测试集目标值的shape是：\n", y_test.shape)


