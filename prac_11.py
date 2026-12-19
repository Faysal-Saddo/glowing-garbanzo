def main():
    row = int(input())
    column = int(input())
    customized_brick(row,column)

def customized_brick(row,column):
    for i in range(row):
        for j in range(column):
           print("  #",end="")
        print("")

main()