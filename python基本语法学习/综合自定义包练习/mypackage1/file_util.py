def print_file_info(filename):
    try:
        f=open(filename,"r",encoding="UTF-8")
        c=f.read()
        print(c)
        f.close
    except:
        print("文件损坏or不存在")



def append_to_flie(filename,data):
    f=open(filename,"a",encoding="UTF-8")
    f.write(data)
    f.close
    return