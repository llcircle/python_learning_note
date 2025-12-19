import numpy as np
#数组引索，切片
a1=np.array([[[1.1],[2.2]],[[3.3],[4.4]]])
b=a1[0,0:2]
print(b)

#形状修改
a1.reshape([-1,1])#传-1意为自动推导
print(a1)#reshape不改变实参
a1.resize([4,1])#resize改变实参！！！
print(a1)
b=a1.T#T不改变实参,转置！！
print(b)

#类型修改
b=a1.astype(np.int64)#不改变实参
print(b)
#数组去重
a2=np.array([[[1,2],[3,4]],[[2,3],[4,5]],[[3,4],[5,6]]])
b=np.unique(a2)#无论里面怎么包，最后都变成一行
print(b)
