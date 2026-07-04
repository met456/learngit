#python中的循环

#1.for in语句

# sum=0
# for x in range(101): #python中的range语句 代表从0开始 小于括号内的数字
#     sum+=x
# print(sum)

#2. while循环

#计算100以内所有奇数的和
sum=0
n=99
while n>0:
    sum+=n
    n=n-2
print(sum)

L = ['Michael','Jackson','Kane']
for name in L:
    print('Hello,%s' %name)


#break语句
#打印1-100数字 在11时退出
n=1
while n<100:
    if n>10:
        break
    print(n)
    n=n+1

#continue语句 可以跳过当前这次循环 比如只要奇数
# if n%2==0:continue


#总结 break结束当前循环 continue进入下一轮循环 两只必须配合if使用

