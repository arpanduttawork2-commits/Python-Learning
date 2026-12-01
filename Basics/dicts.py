d={
    'name':'Arpan',
    'age':23
}
print(d)
print(type(d))

d.update({10:100})
d.update({0:9})
d.update({
    'name':'Dutta',
    102:112
})
print(d)

print(d['name'])


d={}
s="This is a a a a a statement"
l=list(s.split())
for i in l:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
print(d)

print(list(d.keys()))
print(list(d.values()))

print(d.items())

for k,v in (d.items()):
    print(f"{k}:{v}")

