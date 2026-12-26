def get_check_int():
    while True:
        try:
            x = int(input("Input : "))
            print("Correct input!")
            break
        except ValueError:
            #"pass"same as "continue"
            print("It's not an integer")
    return x
def main():
    get_check_int()

main()