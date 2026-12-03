#Class
#Self defined datatype
#Object is an instance of the class
#In each class method the object created is passed as a parameter

class Person:
    def __init__(self, name, gender, phone):
        self.name=name
        self.phone=phone
        self.gender=gender
    def getDet(self):
        self.work="nothing"
        return f'''Name={self.name}, 
Phone={self.phone}, 
Gen={self.gender}'''
a=Person('Arpan','M','99999')
print(a.getDet())
print(a.work)



class Person:
    def __init__(self):
        self.name='john'
        print(id(self))

a=Person()
print(id(a))


class Student:
    def __init__(self, name, gender, marks):
        self.name, self.gender, self.marks=name, gender, marks
    def get(self):
        print(f"My name is {self.name}, gender={self.gender}. I got {self.marks} marks")
    
