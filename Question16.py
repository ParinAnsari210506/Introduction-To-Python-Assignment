# 6) Write a Python program to count the number of characters
# (character frequency) in a string 

a = input("Enter a name")
frequency = {}
for i in a:
    if i in frequency:
        frequency[i] = frequency[i] + 1
    else:
        frequency[i] = 1 

print(frequency)