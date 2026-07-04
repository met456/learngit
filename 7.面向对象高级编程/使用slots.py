#__slots__在python中用于限定实例可以绑定的属性
class Student(object):
    __slots__=('name','age')

s=Student()
s.name='Leon'
s.age=20
# s.score=100 本行会报错 限制了实例的属性只能是name和age

#动态语言的优点之一 动态绑定函数的功能 运行过程中可以新增功能

def Thisisadd():
    pass

Student.Thisisadd=Thisisadd #之后所有实例都可以用这个函数
