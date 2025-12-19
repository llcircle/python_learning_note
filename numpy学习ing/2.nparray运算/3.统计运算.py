import numpy as np
score=np.random.randint(40,100,(10,5))
print(score)
print(np.max(score))
print(np.mean (score))#整体平均值
print(np.mean (score,axis=1))#axis为行或列的指标
print(np.mean (score,axis=0))
print(np.argmax(score))#返回最大值下标（若有多个，返回第一个位置）
print(np.argmax(score,axis=0))