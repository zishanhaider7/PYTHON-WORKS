class animal:
    def __init__(self, name,owner_name):
        self.name=name
        self.owner_name=owner_name

    def show(self):
        print(f"the name of animal is {self.name} and owner is {self.owner_name}")

class cat(animal):
    def __init__(self,name,owner_name,spec):
        super().__init__(name,owner_name)
        self.spec="tiger_ping"

    def show(self):
        super().show()
        print(f" the spec of this cat is {self.spec}")

kitty=cat("kitty","hayato","invisible")
kitty.show()