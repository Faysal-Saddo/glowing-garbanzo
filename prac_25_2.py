
from prac_25 import square_func


def main():
    square_test()

def square_test():
    try:
        assert square_func(2) == 4
    except AssertionError :
        print("2 squared wasn't 4")
    try:
        assert square_func(3) == 9
    except AssertionError :
        print("3 squared wasn't 9")
    try:
        assert square_func(0) == 0
    except AssertionError :
        print("0 squared wasn't 0")

if __name__ == "__main__":
    main()