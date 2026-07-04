#在代码运行期间动态增加功能的方式 称为装饰器

import functools

def outer(func):
    def inner(*args,**kwargs):
        #在执行原函数之前触发
        print('before')
        value=func() #代指被装饰的原函数
        #在执行原函数之后触发
        print('after')
        return value
    return  inner

# 使用@语法 把原函数当作func参数传递进去了

@outer
def sendmessage():
    print('send message')
    return 100

print(sendmessage())

# 装饰器也可以有参数
def log(text):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args,**kwargs):
            print('%s %s()' %(text,wrapper.__name__))
            return func(*args,**kwargs)
        return wrapper
    return decorator

@log('execute')
def test():
    print('test')

test()

import time, functools

def metric(fn):
    @functools.wraps(fn)
    def wrapper(*args, **kw):
        start = time.time()
        value=fn(*args, **kw)
        end = time.time()
        print('%s executed in %s ms' % (fn.__name__, end - start))
        return  value
    return wrapper

# 测试
@metric
def fast(x, y):
    time.sleep(0.0012)
    return x + y;

@metric
def slow(x, y, z):
    time.sleep(0.1234)
    return x * y * z;

f = fast(11, 22)
s = slow(11, 22, 33)
if f != 33:
    print('测试失败!')
elif s != 7986:
    print('测试失败!')

def decorator(func):
    def wrapper(*args, **kwargs):
        print('begin call')
        func(*args, **kwargs)
        print('end call')
    return wrapper

@decorator
def plus(a, b):
    print('plus:', a, b)

plus(1, 2)




