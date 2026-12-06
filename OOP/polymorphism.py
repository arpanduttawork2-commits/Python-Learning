class poly1:
    def __init__(self):
        pass
    def sum(self,a,b):
        return a+b

class poly2(poly1):
    def __init__(self):
        super().__init__()
    def sum(self, a,b,c=0):
        if c==0:
            return super().sum(a,b)
        return a+b+c

a1=poly2()
print(a1.sum(1,2))

#python does not support direct method overloasding


#Mthod everriding
class Animal:
    def __init__(self):
        pass
    def sound(self):
        print('meow')

class Dog:
    def sound(self):
        print('Bark')

d=Dog()
d.sound()

#Operator Overlaoding

class Add:
    def __init__(self,a):
        self.a=a
    def __add__(self, other):
        return self.a*other.a

x=Add(3)
y=Add(4)
print(x+y) #12