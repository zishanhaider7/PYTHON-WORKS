class team:
    def __init__(self,name,salary):
        self.name=name
        self.salary= salary

    @classmethod
    def fromStr(cls,string):
        return cls(string.split(",")[0],string.split(",")[1] )

string="admino,700000"

godlike=team.fromStr(string)

print(godlike.name)
print(godlike.salary) 