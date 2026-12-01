d={i:i**2 for i in range(5)}
print(d)
import json
#Json
d={
    'name':'Arpan',
    'age':23
}

s=json.dumps(d)
print(s, type(s))

s1=json.loads(s)
print(s1, type(s1))

a1='''[
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 30},
    {"name": "Charlie", "age": 28}
]'''

d=json.loads(a1)
print(d,type(d), type(d[0]), d[0])