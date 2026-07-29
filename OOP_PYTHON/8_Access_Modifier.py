"""
             *** public acces modifier ***

we can accees it directly
"""
class godlike:
    def __init__(self):
        self.god="Admino"
        # self.playername=name

p1 = godlike()
print(p1.god)

print(p1.__dir__())


"""
                    ***private access modifier ***

How to make an attribute(self.god) private
 => use double underscore(__) to make an attribute private

                we cannot acces it directly we need a specific method to acces it 

How to access any private attribute

 => use     objectname._class__attribute 
    ex=>    print(p2._private__name)
"""

class private:
    def __init__(self):
        self.__name="godmino"

p2=private()
print(p2._private__name)



"""
an attribute with single underscore (_) is noramally accessable
we dont need any indirect method to acces it is like private

"""
class general:
    def __init__(self):
        self._name="godlike_admino"

slug=general()
print(slug._name)

