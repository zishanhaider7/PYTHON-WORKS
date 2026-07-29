"""
                                            📒 Hierarchical vs Hybrid Inheritance

Hierarchical Inheritance	                                                Hybrid Inheritance
One parent class is inherited by multiple child classes.                	Combination of two or more types of inheritance.
One parent → Many child classes.                                            Can combine single, multiple, multilevel, or hierarchical inheritance.
Simple and easy to understand.                                              More complex than hierarchical inheritance.
Promotes code reusability by sharing common features.                   	Promotes code reusability in more complex class structures.
Example: Person → Student, Teacher, Doctor                               	Example: Animal → Mammal, Bird → Bat

"""



# class person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def show(self):
#         print(f"the name of the person is {self.name} and his age is{self.age}")

# class teacher(person):
#     def subject(self):
#         print(f"{self.name} teches MATHEMATICS")

# class profession(person):
#     def role(self):
#         print(f"the role of {self.name}  is esport player")

# a=profession("zishan",20)

# a.role()








class gamer:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def show(self):
        print(f"Name = {self.name}")
        print(f"Age = {self.age}")

class team:
     def give(self):
        print(f"the team naem is TAG")


class codm(gamer):
    def show(self):
        print(f"{self.name} is a great codm player")

class player(gamer,team):
    
    def show(self):
        super().show()
        print(f"{self.name} is a gamer")


a=player("jonathan",20)
a.show()
a.give()