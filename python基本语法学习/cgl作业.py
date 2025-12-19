# while True:
#     a=int(input("player1 : 1.石头；2.剪刀；3.布"))
#     b=int(input("player2 : 1.石头；2.剪刀；3.布"))
#     if(a==b):
#         print("再来一局")
#     elif(a==1 and b==2):
#         print("player1胜利")
#         break
#     elif(a==2 and b==3):
#         print("player1胜利")
#         break
#     elif(a==3 and b==1):
#         print("player1胜利")
#         break
#     elif(b==1 and a==2):
#         print("player2胜利")
#         break
#     elif(b==2 and a==3):
#         print("player2胜利")
#         break
#     elif(b==3 and a==1):
#         print("player2胜利")
#         break
weeker="星期一星期二星期三星期四星期五星期六星期天"
weekid=int(input("输入星期对应数字（1——7）："))
pos=(weekid-1)*3
print(weeker[pos:pos+3])