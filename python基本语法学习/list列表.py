list1=[1,"1",2,3,"你是",'1']
del list1[0]
list1.remove("1")
a=len(list1)
print(list1)
def myprint(list2):
    print(list2)
myprint(list1)    
for x in list1:
    print("输出",x)

