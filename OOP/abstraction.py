from abc import ABC, abstractmethod
class User:
    @abstractmethod
    def login(self):
        pass

class Customer(User):
    def login(self):
        gotp=self.auth()
        otp=int(input('Enter the OTP:'))
        
        if gotp==otp:
            print('Customer logged in')

        else:
            print('Login Failed. Wrong OTP')

    
    def auth(self):
       import random
       otp=random.randint(1000,9999)
       print('Your OTP is ',otp) 
       return otp


class Seller(User):
    def login(self):
        print('Seller logged in')

c=Customer()
c.login()
s=Seller()
s.login()
u=User()
u.login()

