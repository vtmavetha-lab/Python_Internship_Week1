#4. Count vowels and consonants in a string.
text = input("Enter a string: ")

vowels = 0
consonants = 0

for ch in text.lower():
    if ch in "aeiou":
        vowels += 1
    elif ch.isalpha():
        consonants += 1

print("Number of vowels:", vowels)
print("Number of consonants:", consonants)