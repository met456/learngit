# 生成器generator 把列表的[]改成() 即可一边循环 一边计算

# 那么怎么变例 genarator的元素呢？ 可以采用 next（）2 函数
def odd():
    print('step1')
    yield 1;
    print('step2')
    yield 2;
    print('step3')
    yield 3;

print(odd())        #<generator object odd at 0x106888890> 证明这是一个generator函数
                    # 区别于普通函数的顺序执行 generator函数执行到yield会返回 再次调用会从上次的yield处开始

print(next(odd()))
print(next(odd()))  #连续输出两个step 1 为什么？ 原因在于我们连续两次调用生成了两个generator对象 我们要统一成一个对象才可以
g=odd()
print(next(g))
print(next(g))

#练习-杨辉三角

def triangles():
    L=[1]
    while True:
        yield L
        L=[1]+[L[i]+L[i+1] for i in range(len(L)-1)]+[1]

n = 0
results = []
for t in triangles():
    results.append(t)
    n = n + 1
    if n == 10:
        break

for t in results:
    print(t)

if results == [
    [1],
    [1, 1],
    [1, 2, 1],
    [1, 3, 3, 1],
    [1, 4, 6, 4, 1],
    [1, 5, 10, 10, 5, 1],
    [1, 6, 15, 20, 15, 6, 1],
    [1, 7, 21, 35, 35, 21, 7, 1],
    [1, 8, 28, 56, 70, 56, 28, 8, 1],
    [1, 9, 36, 84, 126, 126, 84, 36, 9, 1]
]:
    print('测试通过!')
else:
    print('测试失败!')