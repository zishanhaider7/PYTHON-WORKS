#1.  udate method

mark_1 ={1: 90,
         2:100,
         3:97,
         4:95}

mark_2 ={5:78,
         6:89,
         7:77}


# mark_1.update(mark_2)   # used to combine both marks   

print(mark_1)


# 2. clear method 

mark_1.clear()
print(mark_1)

#  to make the empty set we have to use only {}

empt = {}   # empty set


# 3.  pop method
a ={1:100,2:99,3:90,4:900}
a.popitem()
print(a)