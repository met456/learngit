#dict全程dictionary 即别的语言中的map 通过键值对一一对

names=['Michael','Olise']
scores=['95','100']

d={'Michael':95,'Olise':100}
print(d['Michael']) #初始化

#除了初始化 也可以通过key放入
d['Adam']=67

print(d)
print(d.get("Michael"))

#删除一个key 可以用pop方法
d.pop("Adam")
print(d)

#set 也是一组key的集合
Resident=["Leon","Ada","Ashley"] #提供一个list作为输入集合
s=set(Resident)
print(s)

#重复的元素在list中会被过滤
s.add('Luiz')
print(s)

# set可以看作数学上的两个集合 因此也可以做数学上的各种交叉
#。&为交集 ｜为并集

