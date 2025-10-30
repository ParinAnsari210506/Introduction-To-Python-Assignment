# Write a Python program to sum of three given integers. However, if
# two values are equal sum will be zero
num1 = int(input("Enter num 1 :"))
num2 = int(input("Enter num 2 :"))
num3 = int(input("Enter num 3 :"))
print(f"num1 : {num1} num2 : {num2} num3 : {num3}")

if num1==num2 or num2==num3 or num3==num1:
    Total = 0
    print("There are any two number are same so the total are 0")
else:
    sum = num1+num2+num3
    print(f"There are any number are  not same so the total there number sum : {sum}")
