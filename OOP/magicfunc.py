class Number:
    def __init__(self,a,b,c):
        self.a, self.b,self.c=a,b,c

    def __add__(self, other):
        return (self.a*self.b*self.c)+(other.a*other.b*other.c)

a=Number(1,2,4)
b=Number(1,3,4)

print(a+b)