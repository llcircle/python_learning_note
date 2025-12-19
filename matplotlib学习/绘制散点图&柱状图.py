import matplotlib.pyplot as plt
import random

#设置中文
from pylab import mpl
mpl.rcParams["font.sans-serif"]=["SimHei"]
mpl.rcParams["axes.unicode_minus"]=False

x=[1,22,2,2,2,2,11,1,1,31,4]
y=[7,33,4,5,7,6,8,17,6,23,21]

plt.figure(figsize=(20,8),dpi=100)

plt.scatter(x,y)

plt.show()

#柱状图
name=['a','b','c','d','e']
x=range(len(name))
y=[114,524,19,19,810]
plt.figure(figsize=(20,8),dpi=100)
plt.bar(x,y,color=['b','r','g','y','c'],width=0.7)
plt.xticks(x,name)
plt.grid()
plt.title("电影")
plt.show()