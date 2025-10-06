#Write a program to calculate the sum of whole numbers.

num_range = int(input("Enter the number range to calculate the sum: "))

sum = 0
for i in range(0,num_range):
    sum = i + sum
print("The sum of your number range is:", sum)