#map函数 接收两个参数 一个（2 函数，Iterable）
from functools import reduce
from sre_parse import DIGITS

from fastjsonschema.ref_resolver import normalize
from prompt_toolkit.key_binding.bindings.named_commands import capitalize_word, yank_pop

from 高级特性.生成器 import results


def a(x):
    return x*x

b=map(a,[1,2,3,4])  #把函数作用在iterable对象的每一个元素病吧结果生成一个新的iterable
print(list(b))

print(list(map(str,[1,2,3,4])))         #把每个元素转换为字符串

#reduce函数   把一个函数作用在一个序列上 接收两个参数（2 函数，序列） reduce把结果继续与序列的下一个元素做计算
# reduce(f,[x1,x2,x3,x4]) = f(f(f(x1,x2),x3)),x4)
#比如序列求和
def f(x,y):
    return x+y

print(reduce(f,[1,2,3,4]))



def normalize(name):
    l=[]
    for w in name.split():
        l.append(w.capitalize())
    return ' '.join(l)

L1=['adam', 'LISA', 'barT']
L2=print(list((map(normalize,L1))))     #map返回的是iterator对象 要用list把元素列出来

def mul(x,y):
    return x*y

def prod(L):
    return reduce(mul,L)

print('3 * 5 * 7 * 9 =', prod([3, 5, 7, 9]))

def str2float(s):
    def f1(x,y):
        return x*10+y
    parts=s.split('.')
    DIGITS={'0':0,'1':1,'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9}
    integer=reduce(f1,map(DIGITS.get,parts[0]))
    decimal=reduce(f1,map(DIGITS.get,parts[1]))
    return integer+decimal/10**len(parts[1])
s='123.456'
print(str2float(s))











