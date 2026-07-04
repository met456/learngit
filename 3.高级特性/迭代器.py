#可以被next函数调用并不断返回下一个值的对象成为迭代器 Iterator
from PIL.ImageSequence import Iterator

#isinstance（）可以判断一个对象是否是Iterator对象

print(isinstance([],Iterator))
#iter函数可以把iterable变成iterator

#凡是可以用于for循环的对象都是Iterable类型
#凡是可作用于next（）—函数的对象都是Iterator类型
#for循环本质是不断调用next函数来实现的
