#python的class中有许多特殊用途的函数 可以帮助定制类
class Student( object):
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return 'Student object (name: %s)' % self.name

stu=Student('met')
print(stu)

#一个类想被用于循环 需要用__iter__()，__next__()来实现

class Fib(object):
    def __init__(self):
        self.a, self.b = 0, 1

    def __iter__(self):
        return self

    def __next__(self):
        self.a, self.b = self.b, self.a + self.b
        if self.a > 100000:
            raise StopIteration()
        return self.a

for n in Fib():
    print(n)

#这两种方法可以迭代类 但是还是不能当作list来使用
#getitem方法可以按下标获取类的元素

class Fib(object):
    def __getitem__(self, n):
        if isinstance(n, int):
            a, b = 1, 1
            for i in range(n):
                a, b = b, a + b
            return a

f=Fib()
print(f[0])

#动态获取属性的方法 getattr

class Student(object):
    def __init__(self, name):
        self.name = name
    def __getattr__(self, attr):
        if attr=='score':
            return 99

s=Student('met')
print(s.score)

#__call__方法 直接对实例进行调用

class Student(object):
    def __init__(self, name):
        self.name = name
    def __call__(self):
        print('My name is %s.' % self.name)

s=Student('met')
s()