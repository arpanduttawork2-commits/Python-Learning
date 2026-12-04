#Simple

class A:
    def __init__(self,a):
        self.a=a
    def funcA(self):
        print('A function')

class B(A):
    def __init__(self, a,b):
        super().__init__(a)
        self.b=b

    def funcB(s):
        print('B function')

obj1=B(1,2)
print(obj1.a)
obj1.funcB()


class C(B):
    def __init__(self, a,b,c):
        super().__init__(a,b)
        self.c=c

    def funcC(self):
        print('Function C')
o1=B(34,21)
o2=C(390,892,902)
print(o2.a)
print(o2.funcB())
print(o2.funcC())
o2.funcA()

o1.funcA()
o1.funcB()


class D:
    def __init__(self,d):
        self.d=d
    def funcD(self):
        print(f"D={self.d}")

class E:
    def __init__(self,e):
        self.e=e
    def funcE(self):
        print(f"E={self.e}")

class F(D,E):
    def __init__(self, d,e,f):
        super().__init__(d)
        E.__init__(self,e)
        self.f=f
    def funcF(s):
        print(f'F={s.f}')

o3=F(1,2,3)
o3.funcF()
o3.funcE()
print(o3.e)