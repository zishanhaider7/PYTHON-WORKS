"""    
                                  FILTER
filter function is used to filter the all iterable in the sequence 

syntax:

filter(predicate,iterable)
predicate = function

we can use lambda function in filter
"""

a=[2,1,23,43,2,5,6,8,7]

def func(a):
     return a>10

nfilter = list(filter(func,a))
print(nfilter)

lfilter= filter(lambda a:a%2 ==0,a)
print(list(lfilter)) 