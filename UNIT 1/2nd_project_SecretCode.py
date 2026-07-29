# random.choice(string.ascii_letters)
# random.choice(string.ascii_lowercase)
# random.choice(string.ascii_uppercase)
# random.choice(string.digits)

import random
import string

msg = input("Enter your messege here")
rndm=''.join(random.choice(string.ascii_letter) for _ in range(3))
print(rndm)
if(len(msg)<3):
    print(msg[::-1])

else:
   encoded = "abc"+msg[1:]+msg[0]+"abc"
   print(encoded)

# decoding
code =input("enter the code here to decode")
if (len(code)<3):
    print(code[::-1])

else:
    code = code[3:-3]
    decode = code[-1] +code[0:-1]
    print(decode)