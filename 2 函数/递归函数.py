#经典递归函数

def fact(n):
    if n==1:
        return 1
    return n*fact(n-1)

# print(fact(3))

#优化递归函数 可以采用尾函数的方式 及不返回表达式 返回函数本身

def fac_tail(n,product):
    if n==1:
        return product
    return fac_tail(n-1,n*product)
print(fac_tail(3,1))

def hanoi(n,start,assist,end):
    if n==1:
        print(start,'->',end)
        return 
    hanoi(n-1,start,end,assist)
    print(start,'->',end)
    hanoi(n-1,assist,start,end)

hanoi(3,'A','B','C')


