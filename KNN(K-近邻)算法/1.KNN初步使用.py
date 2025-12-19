from sklearn.neighbors import KNeighborsClassifier
x=[[1],[2],[10],[20]]
y=[0,0,1,1]
estimator=KNeighborsClassifier(n_neighbors=1)
estimator.fit(x,y)
print(estimator.predict([[100]]))
