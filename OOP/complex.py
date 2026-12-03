s='1+2i'

def check(s:str):
    if(not s.endswith('i')):
        return False
    else:
        partition=max(s.rfind('+'), s.rfind('-'))
        real=s[:partition]
        imag=s[partition+1:]
        try:
            real=float(real)
            imag=float(imag[:-1])
            print(f"Real={real} Imaginary={imag}")
            c=complex(real, imag)
            print(f"Complex num created:{c}")
            return True
        except Exception as e:
            return False


class Complex:
    def __init__(self,c):
        self.cpx=c
        self.check(c)


    def check(self, s:str):
        print('CALLING CHECK FOR', self.cpx)
        if(not s.endswith('i')):
            c=complex(0,0)
            self.cpx=c
            print('Number could not be created due to Invalid Format. Default value placed.')
            return False
        else:
            partition=max(s.rfind('+'), s.rfind('-'))
            real=s[:partition]
            imag=s[partition+1:]
            try:
                real=float(real)
                imag=float(imag[:-1])
                print(f"Real={real} Imaginary={imag}")
                c=complex(real, imag)
                print(f"Complex num created:{c}")
                self.cpx=c
                return True
            except Exception as e:
                c=complex(0,0)
                self.cpx=c
                print('Number could not be created due to Invalid Format')
                return False


    def op(self, c2, op):
        add=lambda c1,c2: c1+c2
        sub=lambda c1,c2: c1-c2
        mul=lambda c1,c2: c1*c2
        div=lambda c1,c2: c1/c2
        d={
            '+':add,
            '-':sub,
            '*':mul,
            '/':div
        }
        res=d.get(op)(self.cpx,c2.cpx)
        if(not res):
            return "Action not supported"
        else: 
            res=str(res)
            return res[1:len(res)-2]+'i'


    def __str__(self):
        if self.cpx.imag<0:
            return f"{self.cpx.real}{self.cpx.imag}i"
        else:
            return f"{self.cpx.real}+{self.cpx.imag}i"
    



c1=Complex('1+2i')
res=(c1.op(Complex('10+2i'),'*'))
print(res)
print(c1)