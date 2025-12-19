import pandas as pd
from sklearn.model_selection import train_test_split,GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
data=pd.read_csv("KNN(K-近邻)算法\data\FBlocation\\train.csv")
print(data.head())
print(data.shape)
#缩小数据集
partical_data=data.query("x>2 & x<2.5 & y>2 & y<2.5")
print(partical_data.shape)
#时间特征选择
times=pd.to_datetime(partical_data["time"],unit='s')
print(times.head())#全是1970年，因为数据脱敏了
times=pd.DatetimeIndex(times)
# print(times.day)
# print(times.hour)
# print(times.minute)
# print(times.second)
# print(times.weekday)
partical_data=partical_data.assign(day=times.day)
partical_data=partical_data.assign(hour=times.hour)
partical_data=partical_data.assign(weekday=times.weekday)
print(partical_data.head())
place_counts=partical_data.groupby("place_id").count()
#删除出现次数少的地点
place_counts=place_counts[place_counts["row_id"]>3]
partical_data1=partical_data[partical_data['place_id'].isin(place_counts.index)]
print(partical_data1.shape)
#确定特征值&目标值
x=partical_data1[['x','y','day','hour','weekday']]
y=partical_data1['place_id']
print(x.head())
print(y.head())
#划分训练集和测试集
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.25,random_state=2)
print(x_train.head())

#标准化
transfer=StandardScaler()
x_train=transfer.fit_transform(x_train)
x_test=transfer.transform(x_test)
print(x_train)
#KNN+cv算法
estimator=KNeighborsClassifier()
param_grid={"n_neighbors":[3,5,7,9]}
estimator=GridSearchCV(estimator,param_grid,cv=3,n_jobs=-1)
estimator.fit(x_train,y_train)

score=estimator.score(x_test,y_test)
print("准确率：",score)


y_pre=estimator.predict(x_test)
print("预测值：\n",y_pre)

print("最佳参数：",estimator.best_params_)
print("最佳估计器：",estimator.best_estimator_)
print("最佳分数：",estimator.best_score_)
