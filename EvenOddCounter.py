# Count list values that are divisible by two and those that are not.
numbers = [1, 2, 3, 4, 5]
even_count = 0
odd_count = 0

for number in numbers:
    # The remainder is zero only for an even number.
    if number % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("Even count:", even_count)
print("Odd count:", odd_count)
