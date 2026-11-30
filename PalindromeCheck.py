# Reverse the number and compare it with the original value.
number = 12345678987654321
original_number = number
reverse_number = 0

while number > 0:
    # % 10 extracts the rightmost digit.
    digit = number % 10
    # Append the digit to the reversed number.
    reverse_number = reverse_number * 10 + digit
    # // 10 removes the processed digit from the original number.
    number //= 10

if reverse_number == original_number:
    print("The number is a palindrome")
else:
    print("The number is not a palindrome")
