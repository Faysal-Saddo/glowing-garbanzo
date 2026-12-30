from prac_25 import square_func

def main():
    test_square()

def test_square():
    assert square_func(2) == 4
    assert square_func(-2) == 4
    assert square_func(3) == 9

main()
