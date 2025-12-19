import numpy as np
score=np.random.randint(40,100,(10,5))
print(score)
b=np.all(score[0:2,:]>60)#判断前两行是否全部>60
print(b)
b=np.any(score[0:2,:]>60)#判断前两行是否存在>60
print(b)

#三元运算符
b=np.where(score>60,1,0)
print(b)
#两个条件的and或any
b=np.where(np.logical_and(score>60,score<90),1,0)
print(b)
b=np.where(np.logical_or(score>60,score<90),1,0)
print(b)