n= int(input("enter the table you want to print"))

print(f"Multiplication table of{n} is here")

try :
    for i in range(1,11):
        print(f"{n} X {i} = {n*i}",hello)

except Exception as e:   
    print(e)        # error get shown here
except ValueError:
    print("error is occured in value")
except IndexError:
    print("error is occured in index")

print("here is some important code ")