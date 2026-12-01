d={
    'name':'Arpan'
}
print(d['name'])

#Adding
d['age']='23'
print(d)

#Updating
d['age']=25
print(d)

#Deleting
del d['age'] #Raises error if key isnt present
print(d)

try:
    del d['phone']
except KeyError as e:
    print(f"{e} not found")

#Removing using pop method
d={
    'name':'Arpan',
    'age':24,
    'phone':'99999'
}



print(d.pop('email', None)) #None is default if key isnt found
print(d)
print(d.get('email'))


#Clearing dictionary
d.clear()
print(d)