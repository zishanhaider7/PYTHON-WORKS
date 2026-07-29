dict = {"Mvp":"Jonathan",
        "Assaulter":"harsh",
        "Assaulter":"kiolamao",
        "shortranger":"HYdro",
        "Igl":"Just jelly",
        2026:"soul"}

print(dict["Mvp"])     # it is used to get value with error 
print(dict.get("Igl"))  # it is used to get the value without error
print(dict.get(2026))


                # to acces the keys

print(dict.keys())

                # to acces the values
print(dict.values())

                # to access both keys and value
        
print(dict.items())


#               acces the dictionary with the help of for loop 

for key in dict.keys():
        print(f"The value of key {key} in dictionary is {dict[key]}")

#               to access the both keys and value in dictionary with the use of for loop 

for key,value in dict.items():
        print(f" we know that {key} is equal to {value}")