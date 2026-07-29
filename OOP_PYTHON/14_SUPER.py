"""
super() is a built-in function used to call 
methods or the constructor (__init__) of the parent class from the child class or one class to the previous one .

"""

class employee:
    def __init__(self,name,id):
        self.name=name
        self.id = id

class programmer(employee):
    def __init__(self,name,id,lang):
        super().__init__(name,id)
        self.lang = lang

    def show(self):
        print(f"{self.name} is a programmer  and his id is {self.id} and language is {self.lang}")

harry = programmer("jonathan",420,"python")
harry.show()