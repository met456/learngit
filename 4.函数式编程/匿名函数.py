#匿名函数即lambda表达式 格式为：lambda [arg1 [,arg2,.....argn]]:expression
print(list(map(lambda x:x*x,[1,2,3,4,5,6,7,8,9])))

#可以把匿名函数赋值给一个变量 也可以作为返回值返回

L=list(filter(lambda n:n%2==1,range(1,20)))
print(L)