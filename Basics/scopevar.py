a=10
def func():

    def greet():
            print("Hello world") 

    greet()
    print(a)
    b=5
    print(b)
    

func()

def func1():
      return "Nigga"

print(func1())


def func2():
    global t
    t=5

func2()
print("t:",t)



def func3():
    x=100
    def func4():
        global x
        x=50
    func4()
    print(x)
func3()
print(x)



