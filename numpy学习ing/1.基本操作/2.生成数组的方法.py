import numpy as np
zeros=np.zeros([3,4])#行，列，全是0
print(zeros)
zeros1=np.zeros_like(zeros)#类似拷贝构造
print(zeros1)

#array和asarray
a1=np.array(zeros)
a2=np.asarray(zeros)
print(a1)
print(a2)
zeros[0,1]=9
print(a1)#array大抵是创建一个新的数组
print(a2)#asarray类似于引用，取别名，或者绑定地址。

#linspace(start,stop,num,endpoint)等差数列,endpoint是否包含最后一个，默认true
range1=np.linspace(0,100,11)#默认为float
print(range1)
#arange(start,stop,step,dtype)等差数列，指定步长，step默认为1
range2=np.arange(0,100,10)
print(range2)

#logspace(start,stop,num)等比数列,10的start次方到10的stop次方，num默认50
log1=np.logspace(0,2,3)
print(log1)