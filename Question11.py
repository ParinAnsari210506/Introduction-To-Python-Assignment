# Write a Python program to test whether a passed letter is a vowel 
# or not.
word = input("Enter a one word")
if len(word)!=1:
    print("Invalid input enter again the one letter only")
else:
    if word in ['A','E','I','O','U','a','e','o','u']:
        print("Its a vowel :",word)
    else:
        print("Its not a vowel : ",word)