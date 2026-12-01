s1="Bat"
s2="Zat"
print(s1<s2) #Lexicographical comparision

# print(ord("va"))

a1='heLlO woRLd'
print(a1.upper())
print(a1.lower())
print(a1.capitalize()) # First word capital, rest small
print(a1.title()) #Each word first letter capital


#Join
s1="This is hello world"
l=set(s1.split())
ns='...'.join(l) #Any iterable can work
print(ns)


l=[1,2,3]
print(l.count(-1))