import os

files = os.listdir()
i=1
for file in files:
    print(file)
    if file.endswith(".png"):
        os.rename(f"{file}",f"{i}_new_.png")
        i += 1

      