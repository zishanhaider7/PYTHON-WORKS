"""
constructor = __init__()

A constructor is a special method (__init__) inside a class that is automatically called 
when an object is created. It is used to initialize the object's attributes.

NOTE : In constructor self argument is automatically called
 we do not have to give the self argument 


                 *** Two type of constructor ***

1. Parameterized constructor               2.Default constructor ( contail only self)

  def __init__(self,name,role):                 def __init__(self):



"""

class player:
    def __init__(self,name,role):
        self.name=name
        self.role=role

    def show(self):
        print(f"{self.name} is a {self.role}")

jonathan=player("amaral","mvp")
spower = player("rudra","shotgun master")
scout = player("tanmay","long range player")
admino= player("admin","assaulter")
joker = player("The joker","most decoarted player")

jonathan.show()
