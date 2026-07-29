"""                              MAP
a map function is used to apply function on all the iterable object in a sequence

syntax :

map(function,iterable)

we can use lambda function in filter

"""

square = lambda a: a*a
lst=[1,3,5,4,2]


fmap = list(map(square,lst))
print(fmap)

lmap= map(lambda n:n*n*n,lst)
print(list(lmap))