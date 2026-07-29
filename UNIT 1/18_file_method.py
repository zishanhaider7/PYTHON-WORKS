"""                 Methods of file

f.read()            to read the file
f.readline()        to read file line by line

f.write()           to write in file
f.writeline()       to write in file line by line


"""

# f= open("17_myfile.txt","r")
# i = 1
# while True:
#     line= f.readline()

#     if not line:
#         break
    
#     m1= line.split(',')[0]
#     m2= line.split(',')[1]
#     m3= line.split(',')[2]
#     print(f"Roll {i} get {m1} marks in English")
#     print(f"Roll {i} get {m2} marks in Math")
#     print(f"Roll {i} get {m3} marks in Sst")
#     i=i+1



f= open("newfile.txt","w")
lines=['tag on top\n','Og on 2nd\n','Godlike on 3rd\n']
f.writelines(lines)

newline=['12','43','42','98']
for line in newline:                # to write in long documentation we use this 
    f.write(line+'\n')