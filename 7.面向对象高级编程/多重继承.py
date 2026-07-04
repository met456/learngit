#多重继承就是可以让子类使用多个父类的方法

class Animal_buru(object):
    pass

class Animal_niaolei(object):
    pass

class Runnable(object):
    pass

class Flyable(object):
    pass

class Dog(Animal_buru,Runnable):
    pass

class Niao(Animal_niaolei,Flyable):
    pass


#MixIn 就是这种多重继承的名称 可以快速组合出子类需要的功能