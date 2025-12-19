import numpy as np
a=np.array([[1,2,3],[3,4,5]])
print(a)
print(a+3)
print(a/2)
print(a.ndim)
#数组加法满足广播机制，只有维数相等，或者某一数组某一维度为1