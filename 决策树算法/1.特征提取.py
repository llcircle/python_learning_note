from sklearn.feature_extraction import DictVectorizer

data = [{'city': '北京', 'temperature': 100}, 
        {'city': '上海', 'temperature': 60},
          {'city': '广州', 'temperature': 30}]

transfer=DictVectorizer(sparse=False)#sparse=True可以节省内存

new_data=transfer.fit_transform(data)
# print(new_data)
#获取属性名
print("属性名字是:\n",transfer.get_feature_names_out())
 

#英文文本特征提取
from sklearn.feature_extraction.text import CountVectorizer

data=['I love machine learning','I love deep learning','I love python']
transfer=CountVectorizer(stop_words=['love'])#stop_words是停用词
new_data=transfer.fit_transform(data)
print(new_data.toarray())
print("属性名字是:\n",transfer.get_feature_names_out())

#中文文本特征提取
import jieba
data = ["我爱机器学习","我爱深度学习","我爱python"]
data = [" ".join(jieba.cut(sentence)) for sentence in data]

transfer = CountVectorizer()
new_data = transfer.fit_transform(data)
print(new_data.toarray())
print("属性名字是:\n", transfer.get_feature_names_out())

#TF-IDF
from sklearn.feature_extraction.text import TfidfVectorizer
data = ["我爱机器学习","我爱深度学习","我爱python"]
data = [" ".join(jieba.cut(sentence)) for sentence in data]

transfer = TfidfVectorizer()
new_data = transfer.fit_transform(data)
print(new_data.toarray())
print("属性名字是:\n", transfer.get_feature_names_out())
