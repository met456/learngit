#和map()类似，filter()也接收一个函数和一个序列。和map()不同的是，filter()把传入的函数依次作用于每个元素，然后根据返回值是True还是False决定保留还是丢弃该元素。
def is_odd(n):
    if n%2==1:
        return True

print(list(filter(is_odd,[1,2,3,4,5,6,7,8,9,10])))

#filter返回的也是惰性序列 需要用list获得所有结果

def is_palidrome(n):
    left=0
    right=len(n)-1
    while left<right:
        if n[left]!=n[right]:
            return False
        left+=1
        right-=1
    return True

print(list(filter(is_palidrome,['abc','abcd','abba','abcba'])))

