import random

# print(computer)

point =0
while point<10:
    lst=[0,1,2]
    player = int(input(
        """
    choose 0 for snake
     1 for water 
     2 for gun\n"""))
    computer= random.choice(lst)

 
    table=[
     ["D","W","L"]
    ,["L","D","W"]
    ,["W","L","D"]
    ]

    result =table[player][computer]

    choice=["snake","water","gun"]
    print(f"player chooose {choice[player]}")

    print(f"computer choose {choice[computer]}")


    if result =="W" :
     point = point+1
     print(f"you win and your current point is {point}")
     
    
    elif result =="D":
        print(f"Draw and your current point is {point}")

    else:
        print(f"computer wins and your current point is {point}")

