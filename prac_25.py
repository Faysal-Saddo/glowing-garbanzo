def main():
    x = int(input("What's x?"))
    print("it is",square_func(x))   

def square_func(x):
    return x*x

if __name__ == "__main__":
    main()