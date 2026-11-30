s1=set([1,2,3,4,5,5,5,5,5,5])
print(s1)

s1={1,2,"a","b"}
print(s1, id(s1))
s1.add(0)
print(s1, id(s1))

#Sets are mutable but not changeable. Tuples are both immutable and unchangeable
#Sets are unordered. 
#Set Methods
print("SETMETHODS")
s1=set([10, 38, 1,2,3,4])

s1.add(5)
s1.add(100)
s1.add(40)
print(s1)

print(f"Removed element: {s1.pop()}")
print(s1)

s1={'apple', 'banana', 'orange', 'berry', 'mango'}
print(s1)
print(s1.pop())
print(s1.pop())

#Numbers look sorted because the hash values are similar for numbers 

#Remove & Discard
s1={1,2,3,4,5}
s1.remove(1)
print(s1)
s1.update({1})
print(s1)
s1.discard(1)
print(s1)

try:
    print("Using remove on unavailable elements")
    s1.remove(32)
except Exception as e:
    print(f"Got '{e}' as the exception")

#Difference
s1={1,2,3,4,5}
s2={3,7,8,89}
s3=s1.difference(s2) #S1-S2
print(f"S3=s1-s2:{s3}")
print(f"S3=s2-s1:{s2.difference(s1)}")

s1={1,2,3}
print(id(s1))
s2={3,4,5}
s1.update(s2)
print(id(s1))
print(f"S1+s2={s1}")

s1={1,2,4}
s2={1,2,3}
print(s1.intersection(s2))

s1=set('Hello')
print('o' in s1)


#Removing duplicates
l1=[1,2,2,3,4,5,5,5,6,7,8,1,8,9,0]
l1=list(set(l1))
print(l1)
print(list(range(10))==l1)

l1=[1,2]
l2=[1,2]
print(l1==l2)