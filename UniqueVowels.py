# Find and count unique vowel characters in a string.
text = "Hello, World!"
vowels = "aeiou"
vowel_list = []

for char in text.lower():
    # Include the character only when it is a vowel not seen before.
    if char in vowels and char not in vowel_list:
        vowel_list.append(char)

print("Unique vowels:", vowel_list)
print("Number of unique vowels:", len(vowel_list))
