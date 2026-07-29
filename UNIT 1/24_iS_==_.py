"""

is   : it is used to compare the identity of the two object
==   : it is used to compare the value    of the two object

"""

a = [1,32,3,21]   
b = [1,32,3,21]

a1 = (1,32,3,21)
b1 = (1,32,3,21)

str1 ="BMPS 2026"
str2 ="BMPS 2026"


print(str1 is str2)       # true because  string is immutable
print(a is b)             # false because list   is mutable 
print(a1 is b1)           # true  because tuple  is immutable

print(str1 == str2)       # true  because string value is same
print(a  == b)             # true  because list   value is same
print(a1 == b1)           # true  because tuple  value is same
