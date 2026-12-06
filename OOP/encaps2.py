class cls:
    stvar=0
    def __init__(self, name):
        self.__name=name
    def getter(self):
        return self.__name
    def setter(self, newname):
        self.__name=newname
    def __pvtmethod(self):
        print('Private method')

class cls1(cls):
    def __init__(self, name):
        super().__init__(name)

a1=cls1('Arpan')
print(a1.__dict__)
print(a1.getter())
print(a1.stvar)

print(type(a1))
print(cls1.mro())

class A:
    pass

class B(A):
    pass
class C(A):
    pass

class E(C):
    pass

class F(B):
    pass
class G(B):
    pass

class D(F,E):
    pass

print(D.mro())