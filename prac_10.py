def main(x):
    print(f"Here's your Square of {x}x{x}")
    print_row(x)

def print_row(number):
    for _ in range (number):
        for _ in range(number):
            print("  ?  ",end="")
        print("\n")

x = int(input())
main(x)