class Student:
    def __init__(self, name, marks):
        self.name=name
        self.__marks=marks
    def __str__(self):
        return f"Name:{self.name}, Marks={self.__marks}"
    def get_marks(a):
        return a.__marks
    def set_marks(self,newmarks):
        self.__marks=newmarks
a=Student('John',59)
print(a)
a.__marks=90
print(a)
print(a.__marks)
print(a.get_marks())
# print(vars(Student))
print(list(vars(Student).keys()))

print(a._Student__marks)
a._Student__marks=90
print(a._Student__marks)

print(a.__dict__)

a.set_marks(62)
print(a)

print(a.__dict__)

class Employee:
    __numberOfEmployees=0
    __lastempid=100
    def __init__(self,empname, salary):
        self.empid=Employee.__lastempid
        self.__empname=empname
        self.__salary=salary
        Employee.__lastempid+=1
        Employee.__numberOfEmployees+=1
    def update(self,newname, newsal):
        self.__empname=newname
        self.__salary=newsal
    @staticmethod
    def get_office_det():
        return {
            "Number Of Employees":Employee.__numberOfEmployees,
            "Last ID":Employee.__lastempid
        }
    @staticmethod
    def emp_det(self):
        return {
            'name':self.__empname,
            'salary':self.__salary,
            'EID':self.empid
        }

e1=Employee('Arun',90000)
print(e1.emp_det(e1))
print(e1.get_office_det())
Employee.__numberOfEmployees=100
print(e1.get_office_det())


print(".")
print(".")
print(".")
print(e1.__dict__)
print(Employee.__numberOfEmployees)
print(Employee._Employee__numberOfEmployees)

print(type(e1))

print(Employee.get_office_det())
print(Employee.emp_det(e1))

print(e1.get_office_det())





#Name mangling Instance variables and methods -> _classname__varname, _classname__funcname
#Name mangling for class variables -> 

