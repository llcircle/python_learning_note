import random#导入随机数包
def myprint(a:list):#画棋盘函数
    
    print("————————————")
    print("|",a[0],"|" ,a[1] , "|" , a[2] , "|")
    print("|",a[3],"|" ,a[4] , "|" , a[5] , "|")
    print("|",a[6],"|" ,a[7] , "|" , a[8] , "|")
    print("————————————")

def p1win(list):#检测P1获胜
    i=0
    while i<3: 
        if list[i]==list[i+1] and list[i+2]==list[i+1]:
            print("p1获胜")
            exit()
        if list[i]==list[i+3] and list[i+3]==list[i+6]:
            print("p1获胜")
            exit()
        i+=1
    if list[0]==list[4] and list[4]==list[8]:
        print("p1获胜")
        exit()
    if list[2]==list[4] and list[4]==list[6]:
        print("p1获胜")
        exit()

def p2win(list):#检测P2获胜
    i=0
    while i<3: 
        if list[i]==list[i+1] and list[i+2]==list[i+1]:
            print("p2获胜")
            exit()
        if list[i]==list[i+3] and list[i+3]==list[i+6]:
            print("p2获胜")
            exit()
        i+=1
    if list[0]==list[4] and list[4]==list[8]:
        print("p2获胜")
        exit()
    if list[2]==list[4] and list[4]==list[6]:
        print("p2获胜")
        exit()
def p1play(a):#P1下棋函数
    myprint(a)
    p2win(a)
    while True:
        while True:
            index=int(input("请p1下棋（输入对应数字）"))
            if index>9:
                print("输入有误，请重新输入!")
                continue
            else:
                break
        i=index==1 or index==2 or index==3 or index==4 or index==5 or index==6 or index==7 or index==8 or index==9
        j=a[index-1]!="X"
        k=a[index-1]!="O"

        if i and j and k:
            a[index-1]="X"
            break
        else: 
            print("输入有误，请重新输入!")
    return a
def p2play(a):#P2下棋函数
    myprint(a)
    p1win(a)
    while True:
        while True:
            index=int(input("请p2下棋（输入对应数字）"))
            if index>9:
                print("输入有误，请重新输入!")
                continue
            else:
                break
        i=index==1 or index==2 or index==3 or index==4 or index==5 or index==6 or index==7 or index==8 or index==9
        j=a[index-1]!="X"
        k=a[index-1]!="O"

        if i and j and k:
            a[index-1]="O"
            break
        else: 
            print("输入有误，请重新输入!")
    return a
def comp2(a):#电脑P2下棋函数
    myprint(a)
    p1win(a)
    print("computer p2 正在下棋...")
    while True:
        index=random.randint(0,8)
        if a[index]!="X"and a[index]!="O":
            a[index]="O"
            break
    return a
def comp1(a):#电脑P1下棋函数
    myprint(a)
    p1win(a)
    print("computer p1 正在下棋...")
    while True:
        index=random.randint(0,8)
        if a[index]!="X"and a[index]!="O":
            a[index]="O"
            break
    return a

a=[1,2,3,4,5,6,7,8,9]#初始化数组
while True:#游戏主循环
    x=int(input("请选择游戏模式：\n1.双人模式；2.人机模式"))
    if x==1:
        while True:
            a=p1play(a)
            a=p2play(a)
    elif x==2:
        while True:
            y=int(input("玩家先手或后手：\n1.先手；2.后手"))
            if y==1:
                while True:
                    a=p1play(a)
                    a=comp2(a)
            elif y==2:
                while True:
                    a=comp1(a)
                    a=p2play(a)
            else:
                print("输入有误,请重新输入")
    else:
        print("输入有误,请重新输入")