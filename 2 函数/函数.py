import math
#调用函数
# abs()
# max()


#数据类型转换
s=str(123)
print(str(1.23))

a=abs #相当于给函数起了别名 a指向abs函数
print(a(-1))

n1 = 255
n2=1000
print(str(hex(n1)))
print(str(hex(n2)))

#python中定义函数需要用到def语句
def my_abs(x):  #括号内传惨 用冒号 缩进内写函数体
    if x>0:
        return x
    else:
        return -x

print(my_abs(-100))

def test():
    pass  #pass用作占位符 什么都不做

def my_abs(x):
    if not isinstance(x,(int,float)):  #isinstance用于判断数据类型是否正确
        return "Wrong"
    if x>0:
        return x
    else:
        return -x

print(my_abs("string"))

import math

def quadratic(a,b,c):
    x1=(-b+math.sqrt(b*b-4*a*c))/(2*a)
    x2=(-b-math.sqrt(b*b-4*a*c))/(2*a)
    return x1,x2

print(quadratic(2,3,1))

#参数类型
