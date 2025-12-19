class student():
    __score=0
    def __init__(self,a,b):
        self.name=a
        self.age=b
    def __str__(self):
        return f"姓名：{self.name},年龄{self.age}:"
    def givescore(self,score):
        __score=score
    def getscore(self):
        return self.__score
    def __le__(self,other):
        return self.__score>other.getscore()
stu1=student("zhangsan",18)
print(stu1)
stu1.givescore(100)
stu2=student("lisi",19)
stu2.givescore(99)
print(stu1<=stu2)

    