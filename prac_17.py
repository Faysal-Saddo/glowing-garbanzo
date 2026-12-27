def main():
    x = get_check_int("What's x? ")
    print(f"x is {x}")


def get_check_int(prompt):
    while True:
        try:
            return(int(prompt)) 
            
        except ValueError:#There is also "IndexError"
            pass
    

main()