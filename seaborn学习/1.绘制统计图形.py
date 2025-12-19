import seaborn as sns
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#绘制单变量分布图

#seaborn.displot()
# 绘制分布图
# data : pandas.DataFrame 或 numpy.ndarray，输入数据
# x : str 或 None，DataFrame 中的列名，用于 x 轴的变量
# y : str 或 None，DataFrame 中的列名，用于 y 轴的变量
# hue : str 或 None，DataFrame 中的列名，用于颜色映射的变量
# row, col : str 或 None，DataFrame 中的列名，用于创建子图的行和列
# weights : numpy.ndarray，用于计算分布函数的观测权重
# kind : str，选择绘图方法 ('hist', 'kde', 'ecdf')
# rug : bool，是否显示边缘刻度
# rug_kws : dict，控制边缘刻度外观的参数
# log_scale : str 或 tuple，设置轴的对数刻度 ('x', 'y', 或 ('x', 'y'))
# legend : bool，是否显示图例
# palette : str 或 matplotlib.colors.Colormap，选择颜色的方法
# hue_order : list，指定 hue 语义的类别级别处理和绘制的顺序
# hue_norm : tuple 或 matplotlib.colors.Normalize，设置 hue 语义的归一化范围
# color : matplotlib color，当不使用 hue 映射时，用于指定单一颜色
# col_wrap : int，以指定的宽度“包裹”列变量，使列分面跨越多行
# row_order, col_order : list，指定行和/或列变量在子图网格中的顺序
# height : float，每个子图的高度（以英寸为单位）
# aspect : float，每个子图的宽高比，`aspect * height` 给出每个子图的宽度（以英寸为单位）

arr=np.random.randn(100)
# sns.displot(arr,kde=True , rug=True,kind='hist')
# plt.show()

#绘制双变量分布图

#绘制散点图
df=pd.DataFrame({'x':np.random.randn(100),'y':np.random.randn(100)})
#sns.jointplot(data=df,x='x',y='y',kind='scatter',height=5,ratio=1)

# x: 第一个变量的数据，通常是DataFrame中的列名或Series对象
# y: 第二个变量的数据，通常是DataFrame中的列名或Series对象
# data: 包含x和y变量的DataFrame对象
# kind: 联合图的类型，可选值有'scatter', 'reg', 'resid', 'hex', 'kde', 'hist'; 默认为'scatter'
# stat_func: 计算相关系数的函数，默认为'spearmanr'
# color: 图形的颜色
# height: 图形的高度（宽度与高度相同）
# ratio: 边缘图与联合图的高度比，默认为5
# space: 边缘图与联合图之间的间距，默认为0.2
# dropna: 是否删除包含缺失值的观测值，默认为True
# xlim: x轴的限制范围
# ylim: y轴的限制范围
# joint_kws: 传递给联合图的关键字参数
# marginal_kws: 传递给边缘图的关键字参数
# annot_kws: 传递给注释的关键字参数
# marginal_ticks: 是否在边缘图上显示刻度，默认为False
# hue: 用于分组的数据，通常是一个分类变量
# palette: 颜色调色板
# legend: 是否显示图例，默认为True
# ax_joint: 用于绘制联合图的Matplotlib Axes对象
# ax_marg_x: 用于绘制x轴边缘图的Matplotlib Axes对象
# ax_marg_y: 用于绘制y轴边缘图的Matplotlib Axes对象

#plt.show()

#绘制二维直方图
# sns.jointplot(data=df,x='x',y='y',kind="hex")
# plt.show()

#绘制核密度估计图
# sns.jointplot(data=df,x='x',y='y',kind="kde")
# plt.show()

#绘制成对双变量分布图
dataset=sns.load_dataset('iris')#seaborn自带数据集
sns.pairplot(dataset)
plt.show()



