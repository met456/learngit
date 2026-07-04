class Animal(object):
    def run(self):
        print('Animal is running...')

class Dog(Animal):
    def run(self):
        print('Dog is running...')

class Cat(Animal):
    def run(self):
        print('Cat is running...')

#当子类中出现和父类相同的方法时 总是会调用子类的方法

#多态 就是不同的对象 调用同一个方法 做出不同的反应

#python的鸭子类型 不需要继承 之需要有父类的方法就行
class Animal(object):
    def make_noise(self):
        print('Animal is making noise')

class Robot(object):
    def make_noise(self):
        print('Robot is making noise')

def make_noise(animal):
    animal.make_noise()

robot=Robot()
make_noise(robot)