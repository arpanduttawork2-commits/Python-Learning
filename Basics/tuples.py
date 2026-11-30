t1=(1,2,4)
t1=t1+(2,)
print(t1)

a,b,c,d=t1
print(a,b,c)

t1=tuple()
print(type(t1))
for i in range(1,11):
    t1+=(i,)
print(t1)

t1=(1,2,3)
print(id(t1))
t1+=(4,) #A new location is allocated and this is a new tuple. Its not the old tuple anymore
print(id(t1))

l1=[1,2,3]
print(id(l1))
l1+=[4]
print(l1)
print(id(l1)) #Id remains same for lists
