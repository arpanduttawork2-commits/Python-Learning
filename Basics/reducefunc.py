from functools import reduce
x=lambda i,j,k=1:max(i,j,k)
l=[29,49,12,43,90]
m=reduce(x,l)
print(m)