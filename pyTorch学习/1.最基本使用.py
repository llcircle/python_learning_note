import torch
print(torch.__version__)

#创建一个未初始化的矩阵
x=torch.empty(5,3)
print(x)

#全0矩阵
x=torch.zeros(5,3)
print(x)

#随机初始化矩阵
x=torch.rand(5,3)
print(x)

#创建一个常量矩阵
x=torch.tensor([5.5,3])
print(x)

#创建一个常量矩阵
x=torch.ones(5,3,dtype=torch.long)
print(x)
x=torch.zeros(5,3,dtype=torch.long)
print(x)

#获取矩阵的形状
print(x.size())

#矩阵加法
y=torch.rand(5,3)
print(x+y)

#索引
print(x[:,1])#前面是行，后面是列

#改变矩阵维度/形状
x=torch.randn(4,4)
y=x.view(16)
z=x.view(-1,8)#-1表示自动推导
print(x.size(),y.size(),z.size()) 

#与numpy协同操作
import numpy as np
#tensor转numpy
a=torch.ones(5)
print(a)
b=a.numpy()
print(b)
#numpy转tensor
a=np.ones(5)
print(a)
b=torch.from_numpy(a)
print(b)