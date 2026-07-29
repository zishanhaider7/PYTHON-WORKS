que =["Q.1  who is the winner of BGIS 2026"
     ,"Q.2  Best shotgun player in the world "
     ,"Q.3  New org name of the jonathan"
     ,"Q.4  Most time mvp in igc "]


ans = [ "soul"
        ,"spower"
        ,"Team apex gaming"
        ,"Jonathan"]

money =0
for i in range(len(que)):
    print(que[i])
    answer = input("Answer ")
    if(answer.strip().lower() ==ans[i].lower()):
        print("congratulation your answer is correct ")
        money = money+100000
        print(f"you won {money}")
    else:
        print("khel khatam ")
        break

print(f"game is over and you won{money} ")

