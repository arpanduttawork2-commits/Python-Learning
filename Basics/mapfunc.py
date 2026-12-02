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
