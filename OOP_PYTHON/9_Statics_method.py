"""
                          Static Method in Python

A static method is a method that belongs to the class but does not use self (object) or cls (class).
It is created using the  (@staticmethod)  decorator.

"""

class Godlike:
    def __init__(self):
        self.name="Godmino"

    @staticmethod
    def add(a,b):
        return a+b 

# add =Godlike()
jod=Godlike()
print(Godlike.add(4,4))