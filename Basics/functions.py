
#Basic Functions
def func(name="NO Name Provided"):
    return f'hello {name}'
print(func('arpan'))

def length(l:list):
    if not isinstance(l,list):
        return "Not a list"
    len=0
    for i in l:
        len+=1
    return len
#Keyword arguments & parameters
def add(a,b):
    print(f"a={a} and b={b}")
    print(a+b)
add(b=4,a=5)



#*args and **Kwargs and variable length arguments

def func1(*args): #args stored in couple, cant be keyword arguments
    print(args)
    l=list(args)
    print(l)
    sum=0
    for i in l:
        if isinstance(i,int):
            sum+=i
    return sum

print(func1(1,2,3,4,5,6,7,8,9,10,"name"))




def func2(**kwargs):
    
    print(kwargs)

func2(a=1,b=2,c=3,name='arpan',age='23')

def func3(*args, **kwargs):
    print(args)
    print(kwargs)


func3(1,2 )