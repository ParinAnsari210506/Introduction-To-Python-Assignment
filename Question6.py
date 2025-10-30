# Write a Python program to get the Fibonacci series of given range.

num = int(input("Enter the number"))
a = 0
b = 1
count = 0

while count<num:
    print(a,end=" ")
    c  = a + b
    a = b
    b = c
    count = count + 1
