from sklearn.datasets import make_classification
import matplotlib.pyplot as plt
from collections import Counter
x,y=make_classification(n_samples=5000,n_features=2,n_informative=2,
                        n_redundant=0,n_repeated=0,n_classes=3,n_clusters_per_class=1
                        ,weights=[0.01,0.05,0.94],random_state=0)
# print(x.shape)
# print(y.shape)
# print(Counter(y))

# plt.scatter(x[:,0],x[:,1],c=y)
# plt.show()

#过采样
from imblearn.over_sampling import RandomOverSampler

ros=RandomOverSampler(random_state=0)
x_resampled,y_resampled=ros.fit_resample(x,y)
# print(Counter(y_resampled))
# plt.scatter(x_resampled[:,0],x_resampled[:,1],c=y_resampled)
# plt.show()
#过采样可以使用SMOTE算法
from imblearn.over_sampling import SMOTE
x_resampled,y_resampled=SMOTE().fit_resample(x,y)
# print(Counter(y_resampled))
# plt.scatter(x_resampled[:,0],x_resampled[:,1],c=y_resampled)
# plt.show()

#欠采样
from imblearn.under_sampling import RandomUnderSampler
rus=RandomUnderSampler(random_state=0)
x_resampled,y_resampled=rus.fit_resample(x,y)
# print(Counter(y_resampled))
plt.scatter(x_resampled[:,0],x_resampled[:,1],c=y_resampled)
plt.show()




