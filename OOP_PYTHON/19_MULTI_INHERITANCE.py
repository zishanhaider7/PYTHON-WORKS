class godlike:
    def __init__(self,name):
        self.name=name

    def show(self):
        print(f"the name of team  is {self.name}")

class og:
    def __init__(self,name):
        self.name=name
    def show_all(self):
        print(f"{self.name} is a esport team and greatest of all time")

class tag(godlike,og):
    def __init__(self,name):
        self.name=name

jonathan=tag("TAG")
jonathan.show_all()
jonathan.show()