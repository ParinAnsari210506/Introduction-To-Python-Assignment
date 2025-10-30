# Write a Python program to count the occurrences of each word in a given sentence.

sentence = input("Enter a sentence: ")

words = sentence.lower().split()

# Create an empty dictionary to store word counts
word_count = {}

# Count each word
for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

# Display the result
print("\nWord occurrences:")
for word, count in word_count.items():
    print(f"{word}: {count}")




