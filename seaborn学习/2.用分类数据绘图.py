import seaborn as sns
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
#类别散点图
data=sns.load_dataset("tips")
print(data.head())
# sns.stripplot(x=None, y=None, hue=None, data=None, order=None, hue_order=None,
#  jitter=True, dodge=False, orient=None, color=None, 
# palette=None, size=5, edgecolor='gray', linewidth=0, ax=None, **kwargs)

# x: 数据集中x轴变量的名称
# y: 数据集中y轴变量的名称
# hue: 数据集中用于分组颜色的变量名称
# data: 包含绘图数据的pandas DataFrame或长格式的数组
# order: x轴变量的类别顺序
# hue_order: hue变量的类别顺序
# jitter: 是否对数据点进行随机抖动以避免重叠
# dodge: 如果hue变量存在，则是否将不同hue的数据点分开
# orient: 变量在绘图中的方向，'v'表示垂直，'h'表示水平
# color: 数据点的颜色，当hue未指定时使用
# palette: 颜色调色板，当hue指定时使用
# size: 数据点的大小
# edgecolor: 数据点边缘的颜色
# linewidth: 数据点边缘线的宽度
# ax: 绘图的matplotlib轴对象
# **kwargs: 其他关键字参数传递给matplotlib的绘图函数

# sns.stripplot(x="day",y="total_bill",hue="time",data=data,jitter=False)
# plt.show()

#若严格的数据不重叠，则使用swarmplot
# sns.swarmplot(x="day",y="total_bill",data=data)
# plt.show()

#类别内数据分布图

#箱形图
# sns.boxplot(x=None, y=None, hue=None, data=None, order=None, hue_order=None, orient=None, color=None, palette=None, saturation=0.75, width=0.8, dodge=True, fliersize=5, linewidth=None, whis=1.5, ax=None, **kwargs)
# x: 数据集中x轴变量的名称
# y: 数据集中y轴变量的名称
# hue: 数据集中用于分组颜色的变量名称
# data: 包含绘图数据的pandas DataFrame或长格式的数组
# order: x轴变量的类别顺序
# hue_order: hue变量的类别顺序
# orient: 变量在绘图中的方向，'v'表示垂直，'h'表示水平
# color: 箱线图的颜色，当hue未指定时使用
# palette: 颜色调色板，当hue指定时使用
# saturation: 颜色的饱和度
# width: 箱线图的宽度
# dodge: 如果hue变量存在，则是否将不同hue的箱线图分开
# fliersize: 异常点的大小
# linewidth: 箱线图边框的宽度
# whis: 定义“须”（whiskers）的范围，可以是浮点数或字符串
# ax: 绘图的matplotlib轴对象
# **kwargs: 其他关键字参数传递给matplotlib的绘图函数

# sns.boxplot(x="day",y="total_bill",data=data,hue="time",palette=['r','y'],saturation=0.1)
# plt.show()

#小提琴图
# sns.violinplot(x=None, y=None, hue=None, data=None, order=None, hue_order=None, bw='scott', cut=2, scale='area', scale_hue=True, gridsize=100, width=0.8, inner='box', split=False, dodge=True, orient=None, color=None, palette=None, saturation=0.75, ax=None, **kwargs)
# x: 数据集中x轴变量的名称
# y: 数据集中y轴变量的名称
# hue: 数据集中用于分组颜色的变量名称
# data: 包含绘图数据的pandas DataFrame或长格式的数组
# order: x轴变量的类别顺序
# hue_order: hue变量的类别顺序
# bw: 核密度估计的带宽，可以是'scott', 'silverman', 浮点数或callable
# cut: 控制小提琴图的尾部延伸长度
# scale: 小提琴图的缩放方式，可以是'area', 'count', 'width'
# scale_hue: 是否根据hue变量缩放小提琴图
# gridsize: 用于计算核密度估计的网格大小
# width: 小提琴图的宽度
# inner: 内部统计图的类型，可以是'box', 'quartile', 'point', 'stick', 或 None
# split: 如果hue变量存在，是否将小提琴图拆分为两半
# dodge: 如果hue变量存在，是否将不同hue的小提琴图分开
# orient: 变量在绘图中的方向，'v'表示垂直，'h'表示水平
# color: 小提琴图的颜色，当hue未指定时使用
# palette: 颜色调色板，当hue指定时使用
# saturation: 颜色的饱和度
# ax: 绘图的matplotlib轴对象
# **kwargs: 其他关键字参数传递给matplotlib的绘图函数

# sns.violinplot(x="day",y="total_bill",data=data)
# plt.show()

#类别内的估计统计
#条形图+置信区间
sns.barplot(x="day",y="total_bill",data=data)
plt.show()
#折线图+置信区间
sns.pointplot(x="day",y="total_bill",data=data)
plt.show()
