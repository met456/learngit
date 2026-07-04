#type()函数既可以返回一个对象的类型，又可以创建出新的类型，

# 要创建一个class对象，type()函数依次传入3个参数：
# class的名称；
# 继承的父类集合，注意Python支持多重继承，如果只有一个父类，别忘了tuple的单元素写法；
# class的方法名称与函数绑定，这里我们把函数fn绑定到方法名hello上。

def create(self):
    print('This is a test')

Create=type('Create',(object,),dict(hello=create))

c=Create()

c.hello()

#metaclass

import errorhelper
