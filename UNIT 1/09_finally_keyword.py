def square(n):
    try:
     sq = n*n
     return sq
    
    except :
        print("error occured")

    finally:
     print("TAG is going to qualify in the final ")

print(square(10))