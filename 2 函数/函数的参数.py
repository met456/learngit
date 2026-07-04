#1.位置参数 就是按顺序传入参数
def nx(x,n): #定义x的n次方函数
    pass

#2.默认参数 在定义函数时 可以静态的指定一个参数值
def plus(x,y=2):
    return x+y
print(plus(2))  #第二个参数指定过了 直接传第一个参数即可
print(plus(2,2)) #这样也可以

#必选参数在前 默认参数在后（必须）

#定义默认参数要牢记一点 默认参数必须指向不变对象

#3.可变参数
def sum(*numbers):
    sum=0
    for n in numbers:
        sum+=n
    return sum

print(sum(1,2,3,4))

nums=[1,2,3,4]
print(sum(*nums))
nums.append(5)
print(sum(*nums))
#把nums这个list作为可变参数传进去 改变list的值就可以改变参数

#4.关键字参数 #允许传入0个或人一个含参数名的函数

def person(name,age,**kw):
    print('name:',name,'age:',age,'other:',kw)

person('Leon',20,job='police')

# **kw需要传入的是一个dict 也就是可以像可变参数一样传入一个写好的dict

#5.命名关键字函数 限制传入的参数名字。命名关键字必须用*来分割

def person(name,job,*,city,gender):
    print(name,job,city,gender)

# person('Leon','police','manchester','man')  错误的写法 会报错 命名关键字必须传入参数名
person('Leon','police',city='manchester',gender='man')

def f1(a, b, c=0, *args, **kw):
    print('a =', a, 'b =', b, 'c =', c, 'args =', args, 'kw =', kw)

def f2(a, b, c=0, *, d, **kw):
    print('a =', a, 'b =', b, 'c =', c, 'd =', d, 'kw =', kw)

f1(1,2,3,'a','b')

#a、b、c 三个位置参数已经被 1、2、3 填满，剩余的 'a' 和 'b' 没有对应的具名参数可以接收，就全部被 *args 收集成一个元组。

#*args 的作用就是"捞走所有多余的位置参数"。

#定义一个tuple和dict 也能作为参数传入


#练习
# def mul(x, y):
#     return x * y

def mul(*numbers):
    if not numbers:
        raise TypeError('mul() 需要至少一个参数') #抛出异常 raise
    plus=1
    for num in numbers:
        plus*=num
    return plus
    # print(plus)

# 异常	        含义
# TypeError	    类型不对（比如参数数量错误）
# ValueError	值不合法（比如负数开方）
# IndexError	索引越界




# 测试
print('mul(5) =', mul(5))
print('mul(5, 6) =', mul(5, 6))
print('mul(5, 6, 7) =', mul(5, 6, 7))
print('mul(5, 6, 7, 9) =', mul(5, 6, 7, 9))
if mul(5) != 5:
    print('mul(5)测试失败!')
elif mul(5, 6) != 30:
    print('mul(5, 6)测试失败!')
elif mul(5, 6, 7) != 210:
    print('mul(5, 6, 7)测试失败!')
elif mul(5, 6, 7, 9) != 1890:
    print('mul(5, 6, 7, 9)测试失败!')
else:
    try:
        mul()
        print('mul()测试失败!')
    except TypeError:
        print('测试成功!')
