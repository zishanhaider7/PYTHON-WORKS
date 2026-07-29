class employee:
    def __init__(self,name,id):
        self.name=name
        self.id= id
    def show(self):
        print(f"the name of the employee is {self.name} and id is {self.id}")

class programmer(employee):
    def __init__(self,programmer_name,programmer_id,lang):
        self.lang=lang
        super().__init__(programmer_name,programmer_id)


    def show(self):
        super().show()
        print(f"the language of the programmer is {self.lang}")



new= programmer("jonathan","420","python")
print(new.show())