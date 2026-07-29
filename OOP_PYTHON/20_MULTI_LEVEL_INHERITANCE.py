class GrandFather:

    def __init__(self):
        self.land = 20


class Father(GrandFather):

    def __init__(self):
        super().__init__()
        self.house = 2


class Son(Father):

    def __init__(self):
        super().__init__()
        self.bike = 1


s = Son()

print(s.land)
print(s.house)
print(s.bike)