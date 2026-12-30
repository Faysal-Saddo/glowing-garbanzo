#import statistics
#print(statistics.mean([1,100]))  calculates the average

#from random import shuffle
#cards = ["asd",'sdad','ggggg']
#shuffle(cards)

"""
import sys
try :
    print("My name is",sys.argv[1])
except IndexError:
    print("YOU DIDN'T Enter YOUR NAME!")
"""

"""
import sys
arg = 2
if len(sys.argv)<arg:
    print(f"Too few arguments, only{len(sys.argv)} except of {arg} ")
elif len(sys.argv)>arg:
    print(f"Too many arguments,{len(sys.argv)} except of {arg}")
else:
    print("Hello, my name is",sys.argv[1])
"""







def sys_error(x):
    
    import sys
    if len(sys.argv)<x:
        sys.exit(f"Too few arguments, only{len(sys.argv)} except of {x} ")
    elif len(sys.argv)>x:
        sys.exit(f"Too many arguments,{len(sys.argv)} except of {x}")

    print("Hello, my name is",sys.argv[1])







"""
import sys
for arg in sys.argv[1:]:
    print(arg)
sys.exit()

"""








if __name__ == "__main__":
    import sys
    for arg in sys.argv[1:]:
        print(arg)
    sys.exit








