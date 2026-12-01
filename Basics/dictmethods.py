d1={'name':'Arpan'}
d2=d1
print(id(d1),id(d2)) #Same reference
d1['name']='Dutta'
print(d1, d2)

#Copy()
d1={'name':'Arpan'}
d2=d1.copy()
print(id(d1), id(d2))
d1['name']='Dutta'
print(d1, d2)


#Update
d={
    'name':'Arpan',
    'age':23,
    'phone':'99999'
}

d.update({
    'age':'25',
    'phone':'88888',
    'language':['English', 'Hindi']
})
print(d)

#Keys, values and items
print(list(d.keys()))
print(list(d.values()))
print(list(d.items())) #Tuples of (key,val) pairs

#Get()
print(d.get('phone', None))
print(d.get('email',None))

#Pop
print(d.pop('phone', None))
print(d.pop('email',None))
print(d)


#Fromkeys()

print(d)
d[10]=994
d1=d.fromkeys(['name','age','gender'],"Default")
print(d1)

keys=['name','age','gender']
d1={key:d.get(key,'Insert Manually') for key in keys}
print(d1)