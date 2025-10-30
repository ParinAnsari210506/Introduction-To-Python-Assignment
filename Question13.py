# Write a Python program that will return true if the two given
# integer values are equal or their sum or difference is 5.
x = int(input("Enter first num:"))
y = int(input("Enter second num: "))

if x == y:
    print("True (Both numbers are equal)")
elif x + y == 5:
    print("True (Sum is 5)")
elif x - y == 5:
    print("True (Difference is 5)")
else:
    print("False")


