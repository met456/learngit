#读文件
# f=open('D:/python/python_learn/file.txt')
#read读取文件内容
# f.read()
# #clode关闭文件
# f.close()

fpath='/Users/lizhuofan/PycharmProjects/python学习/demo.txt'

with open(fpath) as f:
    s=f.read()
    print(s)