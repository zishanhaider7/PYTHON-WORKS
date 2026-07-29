"""
def(*n) = *    is used to collect argument in the form of tuple
def(**n) = **  is used to collect argument in the form of dictionary


                                Decorator
 A decorator is a way to add extra functionality to a function
 without changing the original function's code.


NOTE : to use decorator we have to use
       @decorator before the function 

"""

def decorator(func):
    def ndecorator(*argument,**kw_argument):
        print("welcome to decorator")
        func(*argument,**kw_argument)
        print("bye visit agian in this decorator")

    return ndecorator

@decorator
def add(a,b):
    print(a+b)

@decorator
def bgis():
    print("You are inside the world of the esport ")


bgis()
add(100,211)
