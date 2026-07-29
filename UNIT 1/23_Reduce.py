"""
to use reduce we have to import (reduce) first from (functools)

reudce function apply the function on first two element and this process work continously 
"""
from functools import reduce

a=[1,2,3,4,5,6,7,8,9]

def sum(a,b):
    return a+b

freduce = reduce(sum, a)
print(freduce)