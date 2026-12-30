#this code counts the occurance of a random number in a range


from random import randint

y =[]

start_range = int(input("Enter the starting range:"))
end_range = int(input("Enter the ending range:"))+1
x = end_range
while x >= 0:

   xy = randint(start_range,end_range)
   y.append(xy)

   x = x-1

for count in range(start_range,end_range):

    print(f"{count} has occured {y.count(count)} ")




   