# Find the largest value by comparing each list item.
numbers = [1, 2, 3, 4, 5]
largest = numbers[0]

for number in numbers:
    # Replace largest only when the current item is bigger.
    if number > largest:
        largest = number

print("The largest number in the list is:", largest)
