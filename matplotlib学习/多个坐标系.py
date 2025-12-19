import matplotlib.pyplot as plt
import random

#设置中文
from pylab import mpl
mpl.rcParams["font.sans-serif"]=["SimHei"]
mpl.rcParams["axes.unicode_minus"]=False

x=range(60)
y1=[random.uniform(15,18) for i in x]
y2=[random.uniform(5,8) for i in x]
fig,axes=plt.subplots(nrows=1,ncols=2,figsize=(20,8),dpi=100)

axes[0].plot(x,y1,label='上海')
axes[1].plot(x,y2,color='r',linestyle=':',label='北京')

x_ticks_label=["11点{}分".format(i) for i in x]
y_ticks=range(40)

# plt.xticks(x[::5],x_ticks_label[::5])
# plt.yticks(y_ticks[::5])
axes[0].set_xticks(x[::5])
axes[0].set_yticks(y_ticks[::5])
axes[0].set_xticklabels(x_ticks_label[::5])

axes[1].set_xticks(x[::5])
axes[1].set_yticks(y_ticks[::5])
axes[1].set_xticklabels(x_ticks_label[::5])
# #添加网格显示
# plt.grid(True,linestyle="--",alpha=0.5)
axes[0].grid(True,linestyle="--",alpha=0.5)
axes[1].grid(True,linestyle="--",alpha=0.5)
# #添加描述信息
# plt.xlabel('温度')  # 使用utf-8编码中文字符作为x轴标签  
# plt.ylabel('时间')  # 使用utf-8编码中文字符作为y轴标签
# plt.title("中午11-12点温度变化",fontsize=20)
axes[0].set_xlabel('温度')  # 使用utf-8编码中文字符作为x轴标签  
axes[0].set_ylabel('时间')  # 使用utf-8编码中文字符作为y轴标签
axes[0].set_title("中午11-12点温度变化",fontsize=20)
axes[1].set_xlabel('温度')  # 使用utf-8编码中文字符作为x轴标签  
axes[1].set_ylabel('时间')  # 使用utf-8编码中文字符作为y轴标签
axes[1].set_title("中午11-12点温度变化",fontsize=20)


# #显示标注之类的
# plt.legend(loc='best')#设置标注位置
axes[0].legend(loc='best')
axes[1].legend(loc='best')
# #图像保存，要在show()前面
plt.savefig("test.png")


plt.show()