class User:
    def __init__(self, name, phone):
        self.name=name
        self.phone=phone
    def login(self):
        return 'User logged in'
    def __logout(self):
        return 'Logged out'

    def __str__(self):
        return str(self.__dict__)


class Student(User):
    def __init__(self, grade):
        super().__init__('u1','002830')
        self.grade=grade
        print(super().login())


s1=Student('10')
print(s1.grade)
print(s1.name)



class Person:
    def __init__(self):
        self.__name='Arpan'
    def get(self):
        print(self.__name)

class Employee(Person):
    def __init__(self):
        super().__init__()

    def getdet(self):
        super().get()

u1=Employee()
u1.getdet()