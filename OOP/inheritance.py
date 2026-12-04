class User:
    teacherID='T100'
    studentID='S100'
    __numberOfPeople=0
    def __init__(self,utype, name, phone):
        self.__num=1
        User.__numberOfPeople+=1
        if utype=='student':
            self.uid=User.studentID[0]+str(int(User.studentID[1:])+1)
            User.studentID=self.uid
            self.uname=name
            self.phone=phone
        else:
            self.uid=User.teacherID[0]+str(int(User.teacherID[1:])+1)
            User.teacherID=self.uid
            self.uname=name
            self.phone=phone

    def updatedet(self, name="", phone=""):
        self.uname=name if name else self.uname
        self.phone=phone if phone else self.phone

    def login(self): 
        print('User logged in')

    def __str__(self):
        return f"""{{
            'name':{self.uname},
            'phone':{self.phone},
            'User Id':{self.uid}
}}"""



class Student(User):
    def __init__(self, name, phone):
        utype='student'
        super().__init__(utype, name, phone)
    


class Teacher(User):
    def __init__(self, name, phone):
        utype='teacher'
        super().__init__(utype, name, phone)
    def det(self):
        print(self._Teacher__num)


s1=Student('Johb','99201')
s1.updatedet(name='John')
t1=Teacher('Alex','99204')

print(s1)
print(t1)

t1.det()