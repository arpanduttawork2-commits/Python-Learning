l1=[1,3,4]
print(l1)

l1="Hello         world".split()
print(l1)

#List comprehension
l1=[i for i in range(0,11)]
l2=[i for i in range(0,11) if i % 2 ==0] #Even
l3=[i for i in range(0,11) if i % 2 !=0] #Odd
print(l1,l2,l3)

s="Arpan Dutta"
l1=[ch for ch in s if ch.isupper()== False and ch !=' ']
print(l1)
s="Arpan Dutta"
words=s.split(" ")
l1=[]
for word in words:
    l1.extend([ch for ch in word])
print(l1)

l1=[i+1 if i%2==0 else i-1 for i in range(1,21)]
print(l1)

l1=[[i*2+1 for i in range(n)] for n in range(1,5)]
print(l1)

l1=[[ch1 for ch1 in "12"] for ch in "arp"]
print(l1)
l1=list("hello   world")
print(l1)


l1=[2,3,4,5,6,7,8]
l1[1:2]=[]
print(l1)

l1=[1,2]
l2=[3,4,5]
l1=l1*2 + l2
print(l1)
l1=[1,2,3,4]
l1=l1+l1[::-1]
print(l1)