#List functions and methods
l1=[1,2,3,4]
print(".....Using append......")
l1.append(5)
l1.append([2,3,4])
print(l1)


l1=[1,2,3,4]
print(f"L1={l1}")
print('...USING entend method.....')
l2=[5,6,7,8]
l1.extend(l2)
print(l1)

#insert
print(".....Using insert function.....")
l1=[1,2,3,4]
print(f"L1={l1}")
l1.insert(0,5)
l1.insert(0,[3,4])
print(l1)

#pop
print(".....Using pop function.....")
l1=[1,2,3,4]
print(f"L1={l1}")
l1.pop(0)
l1.pop(0)
l1.pop(0)
l1.pop(0)
#Error if index not found
l1=[1,2,3,4]
l1.pop() #Pops last element 
print(l1)

#
l1=[1,2,2,4,3,4]
l1[3:4]=[] #Removes an element without throwing error
print(l1)


#Remove method
l1=[1,2,2,3,5,4,5,6]
print(".....Using remove function.....")
print(f"L1={l1}")
l1.remove(5)
print(l1)

#Index method
l1=[1,2,2,3,5,4,5,[4,5],6]
print(".....Using index function.....")
print(f"L1={l1}")
print(l1.index([4,5]))


l2=l1.copy()
print(l2)
print(l1)
l1[0]=4
print(l1)
print(l2)

l1=[1,2,3]
l2=l1
print(id(l1),id(l2)) #Same Ids if copy() not used
l1[0]=5
print(l1)
print(l2)

l1=list(range(50))
print(l1)