"""
tyuiopsdfghjkl;xcvbnm, 
OOP == object oriented programming 

A class is like a container that can store:
    1.Variables (Attributes) → Data
    2.Functions (Methods) → Actions/Behaviors

                                        **defination of class**
A class is a blueprint that groups attributes (data) and methods (behavior) into a single unit.
"""
class person:
    name ="player"
    role="esport player"
    team ="tag"
    def info(self):
        print(f"{self.name} is a {self.role}")

jonathan=person()
jonathan.name="amaral jonathan"
jonathan.role ="mvp"
jonathan.team="Team apex gaming "

jonathan.info()


jelly=person()
jelly.name="just jelly"
jelly.role="IGL"
jelly.team="Team apex gaming "

jelly.info()

spower=person()
spower.name="rudra"
spower.role="shotgun master"
spower.team="Godlike"

spower.info()
