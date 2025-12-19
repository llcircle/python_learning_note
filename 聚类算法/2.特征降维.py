import pandas as pd
from sklearn.feature_selection import VarianceThreshold
from scipy.stats import pearsonr, spearmanr
from sklearn.decomposition import PCA
def var_thre():
    """
    使用方差阈值法进行特征选择。
    该函数读取一个CSV文件,使用VarianceThreshold类移除方差低于阈值的特征列。
    """
    data=pd.read_csv('聚类算法/factor_returns.csv')
    # print(data)
    print(data.shape)
    transfer=VarianceThreshold(threshold=1)#只有那些方差大于或等于 1 的特征会被保留下来。
    transfer_data=transfer.fit_transform(data.iloc[:,1:10])
    # print(transfer_data)
     

def per_demo():
    """
    皮尔逊相关系数
    """
    x1 = [12.5, 15.3, 23.2, 26.4, 33.5, 34.4, 39.4, 45.2, 55.4, 60.9]
    x2 = [21.2, 23.9, 32.9, 34.1, 42.5, 43.2, 49.0, 52.8, 59.4, 63.5]
    print("皮尔逊相关系数:",pearsonr(x1, x2))

def spea_demo():
    """
    斯皮尔曼相关系数
    """
    x1 = [12.5, 15.3, 23.2, 26.4, 33.5, 34.4, 39.4, 45.2, 55.4, 60.9]
    x2 = [21.2, 23.9, 32.9, 34.1, 42.5, 43.2, 49.0, 52.8, 59.4, 63.5]
    print("斯皮尔曼相关系数:",spearmanr(x1, x2))

def pac_demo():
    """
    pac降维
    """
    data = [[2, 8, 4, 5], [6, 3, 0, 8], [5, 4, 9, 1]]
    transfer= PCA(n_components=0.9)
    trans_data=transfer.fit_transform(data)
    """
    n_components 参数用于指定主成分的数量或需要保留的方差比例。
    当 n_components 是一个介于0和1之间的浮点数时，它表示保留的累计方差比例；
    当 n_components 是一个整数时，它表示要保留的主成分数。
    """
    print("保持0.9,降维后的数据为：",trans_data)



if __name__ == '__main__':
    # var_thre()
    # per_demo()
    # spea_demo()
    pac_demo()