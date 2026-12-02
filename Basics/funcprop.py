def add(a,b):
    return a+b

x=add
print(type(x))

l={
    'add':add
}

print(l['add'](1,2))

def square(i):
    return i*i
def sqrt(i):
    return i**0.5
def cube(i):
    return i**3
def cbrt(i):
    return i** (1/3)

def func(l:list, func:function):
    l1=[func(i) for i in l]
    return l1

print(func([1,2,3,4],cube))

def sqr(x):
    def sqrr(y):
        return y*y
    return sqrr(x)
print(sqr(4))