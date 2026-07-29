"""
seek()      It is used to move the current position of the file to the specific point
tell()      It is used to return the current position of the file   / Or /  tell that till how much position is seeked
truncate()  It is used to truncate the file to the specific size 
 truncate == to cut 
"""

with open("19_s8ul.txt","w") as s8ul:
    s8ul.write("get set ready in the hall of fame")
    s8ul.truncate(5)  # it truncate the file to size 5


    # s8ul.seek(5)   # it move the current position to the 5th index 

    # print(s8ul.tell())  # it return 5 because current position is 5


with open("19_s8ul.txt","r") as s8ul:
  
    print(s8ul.read())

    # print(s8ul.tell())  # it return 9 because current position is 9



    
    