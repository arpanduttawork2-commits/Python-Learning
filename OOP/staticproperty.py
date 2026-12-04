#Static variables 
class Student:
    numberOfStudents=0
    def __init__(self,name):
        self.name=name
        Student.numberOfStudents+=1
    def __str__(self):
        return f'My name is {self.name}'

a=Student('a1')
b=Student('a2')
c=Student('a3')
print(a,b,c)
print(Student.numberOfStudents)
Student.numberOfStudents+=1



