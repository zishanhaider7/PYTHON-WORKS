class players:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def __str__(self):
        return f"name of the player is {self.name}"

    def __repr__(self):
        return f"this is repr "
    
    def __call__(self):
        return f"player name is {self.name} and player age is {self.age}"

e= players("harry",10)

print(e())

print(e)
