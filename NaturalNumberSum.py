# Calculate the sum of natural numbers from 1 through the entered number.
number = int(input("Enter a number: "))
# sum() adds all integers in the range from 1 through number.
total = sum(range(1, number + 1))
print("The sum of the first", number, "natural numbers is:", total)
