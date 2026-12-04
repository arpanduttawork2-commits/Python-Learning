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

import json
class Student(User):
    def __init__(self, name, phone, grade):
        super().__init__(name, phone)
        self.grade=grade
        super().login()

    def __str__(self):
        print(type(self.__dict__))
        return json.dumps(self.__dict__)

    

class Teacher(User):
    def __init__(self, name, phone, subject):
        super().__init__(name, phone)
        self.subject=subject


s1=Student('John', '9201', '10')

print(s1)