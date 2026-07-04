# Python内置的sorted()函数就可以对list进行排序：

#sorted函数还可以接收一个key函数来实现自定义排序 比如abs
L = [-15, 18, -5, 20, 23, -26, 5]
print(sorted(L,key=abs))

#现在，我们提出排序应该忽略大小写，按照字母序排序。要实现这个算法，不必对现有代码大加改动，只要我们能用一个key函数把字符串映射为忽略大小写排序即可。忽略大小写来比较两个字符串，实际上就是先把字符串都变成大写（或者都变成小写），再比较。

# 这样，我们给sorted传入key函数，即可实现忽略大小写的排序
# sorted(['bob', 'about', 'Zoo', 'Credit'], key=str.lower)

#进行反向排序 可以传入reverse=True参数
print(sorted([1,2,3,4],reverse=True))

L = [('Bob', 75), ('Adam', 92), ('Bart', 66), ('Lisa', 88)]

#按名字排序
def by_name(t):
    def lower(item):
        return item[0].lower()
    return sorted(t,key=lower)
print(by_name(L))

#按成绩排序
def get_num(t):
    return t[1]
def by_score(t):
    return sorted(t,key=get_num)
print(by_score(L))