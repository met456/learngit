# list为python中的列表 可以随时添加和删除
classmate=['Michael Jackson','Joe','Allie']
print(len(classmate))

# 可以用索引来访问classmate 从0开始
print(classmate[0])
print(classmate[1])

#获取最后一个元素 索引为-1 以此类推 倒数第二第三个为-2 -3
print(classmate[-1])

#list为可变有序表 利用append可以追加元素到末尾
classmate.append('Adam')
print(classmate)

# 也可以插入到指定位置
classmate.insert(1,'Leon')
print(classmate)

#利用pop（）可以删除列表中的元素 括号为空 默认删除末尾元素 括号内可以为索引 删除对应索引元素

#list也可以嵌套使用 可以理解为二维数组
b=['B']
s=['A',b]
print(s[1][0])

#元组tuple 其内容不可变 比list更安全
tuple=('A','B')
print(tuple)

#如果元组内的元素是list 那么也是“可变”的 改变的仅仅是list的指向 tuple还是不变的


#练习
L = [
    ['Apple', 'Google', 'Microsoft'],
    ['Java', 'Python', 'Ruby', 'PHP'],
    ['Adam', 'Bart', 'Bob']
]

print(L[0][0])
print(L[1][1])
print(L[2][2])