#python的if要加： else if 可以省略成elif 根据缩进来进行判断

if 3>2:
    print("yes")

age = 20

if age<18:
    print("child")
elif age>=18:
    print("adult")

#input()读取用户输入 注意input的返回类型为str 可以通过int（）来进行数据转换
# s=input('birth: ')
# birth=int(s)
# if birth<18:
#     print("child")
# if birth>=18:
#     print("adult")

height = 1.75
weight = 80.5
bmi=h=weight/(height*height)
if bmi<18.5:
    print('过轻')
elif bmi>=18.5and bmi<25:
    print('正常')
elif bmi>=25and bmi<=28:
    print('过重')


