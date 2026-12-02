l=[1,2,3,4]
print(l)

checkeven=lambda x:False

l=list(filter(checkeven, l))
print(l)

l1=[1,2,3,4,10,20,30,40]
print(f'l1={l1}, id={id(l1)}')
l1=list(filter(lambda x:x>=10,l1))
print(f'l1={l1}, id={id(l1)}')