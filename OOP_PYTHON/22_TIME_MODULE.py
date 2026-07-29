import time

print(time.strftime("%H - %M - %S"))
print(time.strftime("%d - %m - %y"))


def _while():
    i=0
    while(i<5000):
        print(i)
        i= i+1
    

def _for():
    for i in range(5000):
        print(i)


t1= time.time()
_while()
t1_ =time.time()
wtime=t1_-t1


 

t2=time.time()
_for()
t2_=time.time()
print(f"for   time is ={t2_-t2}")
print(f"while time is ={wtime}")


