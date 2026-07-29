"""
@classmethod → Creates a Class Method

cls → Refers to the Class

Used for:
✓ Accessing class variables
✓ Modifying class variables

self → Object
cls → Class

"""

class player:
    team = "godlike"
    def __init__(self,name):
        self.name="harry"

    def show(self):
        print(f"The name of the player is {self.name} and team is {self.team}")

    @classmethod
    def cmethod(cls,new_team):
        cls.team=new_team

p1=player("jonathan")
p1.show()

p1.cmethod("tag")
p1.show()

print(p1.team)