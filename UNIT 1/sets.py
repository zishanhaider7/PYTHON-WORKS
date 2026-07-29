#           differnce set

a={1,2,3,4,5,6}
 b={8,3,4,5}

 print(a-b)
 print(a.difference(b))


 #         # union and union update

 a={1,2,3}
 b={4,5,6,3}
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  a.union(b)
 print(a|b)   #or 
 print(a.union(b))


 a.update(b)   # to update the union set
 print(a)
 # print(a|b)

 #         #intersection  and intersection update
 a={1,2,3,4,5}
 b={2,3,5,8,9}

 print(a&b)
 print(a.intersection(b))

 a.intersection_update(b)  # to update the intersection set 
 print(a)



         # symmetric differnce

a={1,2,3,4,5}
b={2,3,5,8,9}

 print(a.symmetric_difference(b))
 print(a^b)

 a.symmetric_difference_update(b)   # to update the symmetric difference
 print(a)


a.add(5)   # to add anything in the set
print(a)



         # del    ( to delete the set)
         
a= {1,2,3}
del a
print(a)

        # pop     

