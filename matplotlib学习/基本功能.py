import random
import matplotlib.pyplot as plt

#设置中文
from pylab import mpl
mpl.rcParams["font.sans-serif"]=["SimHei"]
mpl.rcParams["axes.unicode_minus"]=False

plt.figure(figsize=(20,8),dpi=100)
x=range(60)
y1=[random.uniform(15,18) for i in x]
x_ticks_label=["11点{}分".format(i) for i in x]
y_ticks=range(40)
plt.plot(x,y1)
plt.xticks(x[::5],x_ticks_label[::5])
plt.yticks(y_ticks[::5])

#添加网格显示
plt.grid(True,linestyle="--",alpha=0.5)
#添加描述信息
plt.xlabel('温度')  # 使用utf-8编码中文字符作为x轴标签  
plt.ylabel('时间')  # 使用utf-8编码中文字符作为y轴标签
plt.title("中午11-12点温度变化",fontsize=20)

plt.legend()

#图像保存，要在show()前面
#plt.savefig("test.png")


plt.show()