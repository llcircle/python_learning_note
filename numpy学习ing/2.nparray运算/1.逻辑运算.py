import numpy as np
score=np.random.randint(40,100,(10,5))
print(score)
b=score>60
print(b)
score[score>60]=1#对指定位置赋值，改变自身
print(score)