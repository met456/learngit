#判断一个变量的类型

print(type(123))
print(type('123'))
print(type(None))

class Animal(object):
    pass

print(type(Animal()))

#判断一个对象是否是函数
import types
def fn():
    pass

print(types.FunctionType == type(fn))

#isinstance函数用于判断一个对象是否是该类型本身
#如果有继承关系 ininstance判断为父类时也是ture

class Animal(object):
    pass
class Dog(Animal):
    pass
class Hasky(Dog):
    pass

a=Animal()
b=Dog()
c=Hasky()

print(isinstance(b,Animal))

#获取一个对象的所有属性和方法
print(dir('abc'))

class Myobject(object):
    def __init__(self):
        self.x=9
    def power(self):
        return self.x*self.x

obj=Myobject()
print(hasattr(obj,'x')) #有属性x吗
print(hasattr(obj,'y')) #有属性y吗
print(setattr(obj,'y',19)) #设置属性y
print(hasattr(obj,'y')) #有属性y吗
print(getattr(obj,'y')) #获取属性y
print(getattr(obj,'z',404)) #获取属性z，没有则返回默认值404
print(hasattr(obj,'power')) #有属性power吗
print(getattr(obj,'power')) #获取属性power

# 千万不要想着第一次看，就能完全学会，学好。
#
# 第一次就学的目标，就是有个印象，仅此而已。（自学不同于上学时期）
#
# 接下来是重点，实践，实践，实践。
#
# 学以致用，学了就是来用的，如果不用，就等于白学。
#
# python可以做很多事情，Web、爬虫、数据分析、机器学习、自动化运维、自动化测试等等。
#
# 你看看那个领域跟你最贴近，上手最快，或者你最感兴趣的领域，直接上手，找个项目开干。
#
# 干的过程中你就会发现，哎，那个循环应该怎么写来着？这个lambda怎么这么眼熟，@log 这个装饰器和闭包怎么用来着？
#
# 因为你已经学了一遍，所以你明确“知道了自己哪里还不会”。这个就比其他不知道自己哪里不会的强一大截了。
#
# 然后，你再回来看看你当初理解不透彻，或者根本没理解的内容。
#
# 在你的项目中去应用，这下才算是真正的掌握了这个知识点。
#
# 这样的知识点掌握的越来越多，也就是我们所说的有效的积累。
#
# 你在老师这里看到的仅仅是信息，只有在实践过程中用到的，才会积累成知识。