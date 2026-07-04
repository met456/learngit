# Python 中常见的可迭代对象：
#
# | 类型 | 示例 |
# |------|------|
# | 字符串 `str` | `'hello'` |
# | 列表 `list` | `[1, 2, 3]` |
# | 元组 `tuple` | `(1, 2, 3)` |
# | 集合 `set` | `{1, 2, 3}` |
# | 字典 `dict` | `{'a': 1}` |
# | 范围 `range` | `range(10)` |
# | 文件对象 | `open('file.txt')` |
# | 生成器 | `(x for x in range(10))` |
#
# **判断一个对象是否可迭代：**
#
# ```python
# from collections.abc import Iterable
#
# print(isinstance('hello', Iterable))   # True
# print(isinstance([1,2,3], Iterable))   # True
# print(isinstance(123, Iterable))       # False
# ```
#
# 简单说，能用 `for` 循环遍历的就是可迭代对象。

#enumerate函数可以吧list变成索引-元素对
for i,vlaue in enumerate([1,2,3]):
    print(i,vlaue)


def findMinAndMax(L):
    if L==[]:
        return (None,None)
    min = L[0]
    max = L[0]
    for value in L:
        if value>max:
            max=value
        if value<min:
            min=value
    return (min,max)

# 测试
if findMinAndMax([]) != (None, None):
    print('测试失败!')
elif findMinAndMax([7]) != (7, 7):
    print('测试失败!')
elif findMinAndMax([7, 1]) != (1, 7):
    print('测试失败!')
elif findMinAndMax([7, 1, 3, 9, 5]) != (1, 9):
    print('测试失败!')
else:
    print('测试成功!')
