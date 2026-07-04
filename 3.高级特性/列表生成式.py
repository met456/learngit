#python内置的用来创建list的生成式
L=[x*x for x in range(1,11)]
L=[m+n for m in 'ABC' for n in "DRM"]
print(L)

#for循环可以同时使用两个甚至更多变量 比如可以同时遍历dict的key和value
d={'x':'A','y':'B','z':'c'}
for k,v in d.items():
    print(k,'=',v)


#生成式中 if和else的使用

L=[x for x in range(1,10) if x%2==0]   #if 放在for后面时 起到的是筛选作用
L=[x if x %2==0 else -x for x in range(1,10)] #if放在for前面时 必须加else for前面是一个表达式 必须有输出结果 给定一个条件 另外一个条件也必须有输出值
print(L)


#练习
L1=['Hello','World',18,'Apple',None]
L2=[x.lower() for x in L1 if isinstance(x,str)]
print(L2)