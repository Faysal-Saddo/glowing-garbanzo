def main():
    x = get_int()
    print(f"Your value of x is {x}")

def get_int():
    while True:
        try :
            return(int(input("WHat's the value?\n=")))
        except ValueError:
            pass
        

main()