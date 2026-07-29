import os
files = os.listdir()
# print(files)
# print(files[0])
sfile=[]
nfile=[sfile[3:] for sfile in files if sfile != "rename.py"]
print(nfile)


for i in range(5):
    os.rename(f"{files[i]}",f"{i+1}_{nfile[i]}")