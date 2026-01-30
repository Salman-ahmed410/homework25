try:
    age = int(input("Enter your age: "))
    if age < 64:
        print("you can play roblox")
    else:
        print("you are too old to play roblox")
except ValueError:
    print("invalid value type")
else:
    print("no errors")    