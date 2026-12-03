def square(x):
    if x%2==0:
        return x+1
    else:
        return x+2

l=list(map(square, [1,2,3]))
print(l)


#Map(function, iterable) -> calls function on each element of the iterable
cb=lambda x:x**3
print(list(map(cb,[1,2,3])))

l1=(1,2,3)
f=lambda x:x+2
l2=tuple(map(f,l1))
print(l2, l1, id(l2), id(l1))

evod=lambda x: True if x%2==0 else False
print(evod(3))