"""


| Feature          | Class Variable                                 | Instance Variable                |
| ---------------- | ---------------------------------------------- | -------------------------------- |
| Belongs To       | Class                                          | Object (Instance)                |
| Shared?          | Yes, shared by all objects                     | No, each object has its own copy |
| Defined Where?   | Directly inside class                          | Inside methods using `self`      |
| Number of Copies | One copy for the whole class                   | One copy per object              |
| Accessed By      | `ClassName.variable` (recommended)             | `object.variable`                |
| Purpose          | Store common data                              | Store unique data                |
| Example          | School name, company name                      | Name, age, salary                |
| Created When     | Class is defined                               | Object is created                |
| Changing Value   | Affects all objects (if changed through class) | Affects only that object         |

"""

class esport:
    team="Godlike"
    def __init__(self,name):
        self.name=name
    def info(self):
        print(f"Winner of the BMPS = {self.name} and his team name is {self.team}")

player1=esport("godlike_jonathan")
player2=esport("godlike_spower")
player1.info()
print(player1.team)    
print(esport.team)