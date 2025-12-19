import time
f=open("text1.docx","w",encoding="UTF-8")
f.write("hello")
f.close
f=open("text1.docx","a",encoding="UTF-8")
f.write("\nhello")
f.close