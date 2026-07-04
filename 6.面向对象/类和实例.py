#类创建模版
#class 类名(父类):
    # pass

#没有合适的继承类 默认继承object

#创建实例 通过类名+（）实现

class student(object):
    pass

bart=student()
print(bart)

#由于类可以起到模板的作用，因此，可以在创建实例的时候，把一些我们认为必须绑定的属性强制填写进去。通过定义一个特殊的__init__方法

class student(object):
    def __init__(self,name,score):
        self.name=name
        self.score=score

    def print_score(self):
        print('%s:%s' % (self.name,self.score))

    def getgrade(self):
        if self.score>=90:
            return 'A'
        elif self.score>=60:
            return 'B'
        else:
            return 'C'

met=student('met',100)  #self会自动传入
met.print_score()
print(met.getgrade())

#小结：类是模版 实例是吧类的对象实体化 方法就是与实例绑定的函数
