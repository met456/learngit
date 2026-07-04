#面向对象的get set方法 优点是可以在赋值时进行校验

class Student(object):
    def getScore(self):
        return self.__score

    def setScore(self, score):  # 优点是可以在赋值时进行校验
        if not isinstance(score, int):
            raise ValueError('score must be an integer!')
        if score < 0 or score > 100:
            raise ValueError('score must between 0~100!')
        self.__score = score


# 由于写set方法过于复杂 python内置了@property装饰器 可以把方法变成属性来直接使用
class Student(object):
    @property
    def score(self):
        return self.__score

    @score.setter
    def score(self, score):  # 优点是可以在赋值时进行校验
        if not isinstance(score, int):
            raise ValueError('score must be an integer!')
        if score < 0 or score > 100:
            raise ValueError('score must between 0~100!')
        self.__score = score


class Screen(object):
    @property
    def width(self):
        return self._width

    @width.setter
    def width(self,width):
        self._width=width

    @property
    def height(self):
        return self._height

    @height.setter
    def height(self,height):
        self._height=height

    @property
    def resolution(self):
        return self.width*self.height

s=Screen()
s.width=1024
s.height=768
print('resolution=',s.resolution)
if s.resolution == 1024*768:
    print('测试通过!')
else:
    print('测试失败!')