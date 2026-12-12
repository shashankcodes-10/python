info ={
    "name" : "shashank",
    "age"  : 21 ,
    "city" : "delhi"
}

print("my name is",info["name"])  # print specific value

print("my name is",info.get("nam","value not found")) # to apply fallback for error

info.update({"interest":"devops"})   # to append value to the dictionary

for key,value in info.items():
    print(key,value)