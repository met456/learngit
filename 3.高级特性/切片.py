#切片 也就是取List的前n个元素 可以通过循环来取 但是也可以通过切片
L=['Michael','Jackson',"leon"]
print(L[0:1])  #表示取索引从0到1的元素 但不包括1

#因为python支持倒数切片
print(L[-1]) #取倒数第一个元素

#也就可以
print(L[-2:-1])

#还有其他用法

M=list(range(100))
print(M[:10:2]) #前十个数 每两个取一个
print(M[::5]) #所有数 每五个取一个

#字符串和tuple也可以切片

def trim(s):
    while len(s)>0 and s[0]==' ':
        s=s[1:]
    while len(s)>0 and s[-1]==' ':
        s=s[0:-1]
    return s

# 测试:
if trim('hello  ') != 'hello':
    print('测试失败!')
elif trim('  hello') != 'hello':
    print('测试失败!')
elif trim('  hello  ') != 'hello':
    print('测试失败!')
elif trim('  hello  world  ') != 'hello  world':
    print('测试失败!')
elif trim('') != '':
    print('测试失败!')
elif trim('    ') != '':
    print('测试失败!')
else:
    print('测试成功!')