import numpy as np
#np.matmul矩阵乘法
#np.dot数乘或者矩阵乘法都可以。 
a=np.array([[1,2],
            [2,3],
            [3,4]])
b=np.array([[1],
           [2]])
c=np.matmul(a,b)
print(c)
c=np.dot(a,b)
print(c)
c=np.dot(10,a)
print(c)