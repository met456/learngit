#高阶函数除了可以接受函数作为参数外，还可以把函数作为结果值返回。

def lazy_sum(*args):
    def sum():
        ax=0
        for n in args:
            ax=ax+n
        return ax
    return sum #此时返回的是sum函数

#内部函数可以引用外部函数的变量

print(lazy_sum(1,3,5,7,9))
#结果为<function lazy_sum.<locals>.sum at 0x102c94940>

f=lazy_sum(1,3,5,7,9)
print(f()) #此时调用的才是lazysum这个函数

#闭包
#闭包1.外层函数嵌套内层函数
#2.内层函数引用外层函数的变量
#3.外层函数返回内层函数

# def inc():
#     x=0
#     def iner():
#         x=x+1
#         return x
#     return iner   这种情况不行 python解释器会把x当成iner的局部变量 若要在iner里引用x 可以使用nonlocal

def inc():
    x=0
    def iner():
        nonlocal x
        x=x+1
        return x
    return iner
f=inc()     #为什么必须用f指向inc？ 因为f()才是调用inc函数
print(f())

def createCounter():
        x=0
        def counter():
            nonlocal x
            x=x+1
            return x
        return counter

counterA=createCounter()
print(counterA(),counterA(),counterA(),counterA(),counterA())
