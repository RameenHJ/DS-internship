numbers = [12, 45, 7, 89, 34] # Find the largest number in the list
largest = max(numbers)
print(largest)

text = "hello, world!" # Reverse the string using slicing
print(text[::-1])

text = "hello" # Reverse the string using a loop
reversed_text = ""
for char in text:
    reversed_text = char + reversed_text

print(reversed_text)


sentence = input("Enter a sentence: ") # Count the number of vowels in a sentence

count = 0

for char in sentence.lower():
    if char in "aeiou":
        count += 1

print("Number of vowels:", count)


numbers = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = list(set(numbers))
print(unique_numbers)