""" 
        to open the file there are some method

 To open  ->                     open("file name", "mode ")
 To opne in read mode            open("file name", "r")
 To opne in write mode           open("file name", "w")
 To opne in append mode          open("file name", "a")
 To create  a new file           open("file name", "x")
 To close the file               nfile.close()
 'with'  statement               use to automatically closed the file after work done


"""
     

"""
                        'with'  statement  

   with open("file_name","mode") as  __variable__ :
     __variable__.write("__") 
     
"""



"""                           read mode                          """

# nfile = open("17_myfile.txt","r")
# text = nfile.read()
# print(text)


"""                           write mode                         """


# nfile = open("17_myfile.txt","w")
# nfile.write("new content is added in the file ")



"""                           append mode                          """

# nfile= open("17_myfile.txt","a")
# nfile.write("TAG is going to win the BMPS")


"""                           with mode                          """

with open("17_myfile.txt","r") as f:
    text = f.read()
    print(text)