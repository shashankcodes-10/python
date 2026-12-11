# conditional statements
env = input("enter the working environment : ")

if env == "prod":
    print("don't deploy on friday")
elif env =="stag":
    print("update the env to latest")
elif env =="test":
    print("test the env")        
else:
    print("you can deploy on any day")    