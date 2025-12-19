#正态分布
#np.random.normal(loc,scale,size=None)
#loc均值;scale标准差;size输出格式，默认为None,只输出一个值。
import numpy as np
import matplotlib.pyplot as plt

#设置中文
from pylab import mpl
mpl.rcParams["font.sans-serif"]=["SimHei"]
mpl.rcParams["axes.unicode_minus"]=False

x1=np.random.normal(1.75,1,100000000)
plt.figure(figsize=(20,8),dpi=100)
plt.hist(x1,1000)
plt.show()

#均匀分布
#np.random.uniform(下区间，上区间，数量)
x2=np.random.uniform(-1,1,1000)
plt.figure(figsize=(20,8),dpi=100)
plt.hist(x2,1000)
plt.show()


