#this is to try and check custome errors
while True:
    try:
        x = int(input("what's x ?"))
        break
    except ValueError:
        print("x is supposed to be an integer")    

print(f"x is {x}")
        