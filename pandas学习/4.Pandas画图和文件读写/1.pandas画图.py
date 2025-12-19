import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
score=np.random.randint(40,100,(10,5))
score_df=pd.DataFrame(score)
subjects=["chinese","math","english","physics","PE"]
stu=["student"+str(i)for i in range(score_df.shape[0])]
data=pd.DataFrame(score,columns=subjects,index=stu)
print(data)
temp=data["chinese"]
print(temp)
temp.plot(kind='pie')
plt.show()