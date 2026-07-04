#类似于java中的private python可以采用下划线来标识私有属性

class student(object):
    def __init__(self,name,score):
        self.__name=name
        self.__score=score
    def print_score(self):
        print('%s: %s' % (self.__name, self.__score))
        #外部代码想要获取内部属性怎么办？可以用get方法
        def get_name(self):
            return self.__name
        def get_score(self):
            return self.__score
        #想要修改属性怎么办
        def set_score(self,score):
            self.__score=score


class Student(object):
    def __init__(self, name, gender):
        self.name = name
        self.__gender = gender
    def set_gender(self, gender):   #set方法可以对属性的值进行校验
        self.__gender = gender
    def get_gender(self):
        return self.__gender

# 测试:
bart = Student('Bart', 'male')
if bart.get_gender() != 'male':
    print('测试失败!')
else:
    bart.set_gender('female')
    if bart.get_gender() != 'female':
        print('测试失败!')
    else:
        print('测试成功!')


