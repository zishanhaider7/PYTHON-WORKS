"""
# Inheritance

**Definition:**
Inheritance is an OOP feature that allows a 
child class to acquire the attributes and methods of a parent class.

### Important Points

* Promotes **code reusability**.
* Establishes an **IS-A relationship** between classes.
* Child class can use methods and attributes of the parent class.
* Child class can also have its own methods and attributes.
* Child class can **override** parent class methods.
* Reduces code duplication.
* Makes code easier to maintain and organize.

### Terminology

* **Parent Class (Base Class):** Class being inherited from.
* **Child Class (Derived Class):** Class that inherits from another class.

### Syntax


class parent:
    def_________



class Child(Parent):
pass

"""

class employee:
    def __init__(self,name,id):
        self.name=name
        self.id =id

    def info(self):
        print(f"Id of {self.name} is {self.id}")
class player(employee):
    def appreciate(self):
        print(f"you are great {self.name} ")



harry =employee("harry",420)
harry.info()
harry=player("harry",420)
harry.appreciate()
