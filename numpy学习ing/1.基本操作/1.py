import numpy as np
dt=np.dtype([('age',np.int8)])
print(dt)
#reshape改变行列形态
a=np.array([[1,2,3],[4,5,6]])
print(a)
b=a.reshape(1,6)
print(b)
#创建一个默认排列
a=np.arange(24)
print(a)
print(a.ndim)
b=a.reshape(2,3,4)
print(b)
print(b.ndim)

x=np.empty([3,2],dtype=int)
print(x)
#全是0
x=np.zeros(5)
print(x)
x=np.zeros(5,dtype=int)
print(x)
x=np.zeros((2,2),dtype=[('x','i4'),('y','i4')])
print(x)
#若改为ones，全是1
x=np.ones(5)
print(x)
x=np.ones(5,dtype=int)
print(x)
x=np.ones((2,2),dtype=[('x','i4'),('y','i4')])
print(x)
#asarray

