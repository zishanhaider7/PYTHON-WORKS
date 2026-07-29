"""
GETTERS AND SETTERS

Getter:

* Used to access (read) the value of an attribute.
* Can make an attribute read-only if no setter is provided.
* Can perform calculations or processing before returning a value.

Setter:

* Used to modify (update) the value of an attribute.
* Allows validation before changing a value.
* Gives control over what values can be stored in an attribute.

Why do we use Getters and Setters?

* To control access to data.
* To prevent invalid values from being stored.
* To make attributes read-only when needed.
* To add custom logic when reading or modifying data.
* To hide the internal implementation of a class.

Key Idea:

* Without getters and setters, attributes can be read and modified directly from outside the class.
* With getters and setters, the class decides how data is accessed and modified.
* Setters act like a gatekeeper by checking values before allowing changes.

Example:
A setter can prevent invalid data such as:

* Negative age
* Marks greater than 100
* Empty username
* Negative salary

Conclusion:
The main purpose of getters and setters is to provide controlled access to an object's data.


"""

class player:
    def __init__(self,age,role):
        self._age=age
        self._role= role

    @property
    def age(self):                  # getter
        return self._age

    @age.setter
    def age(self,new_age):          # setter
        if(new_age>18):
            self._age=new_age

jonathan= player(24,"mvp")
jonathan.age=20
print(jonathan.age)