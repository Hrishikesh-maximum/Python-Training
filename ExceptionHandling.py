# Handle invalid input and division by zero safely.
try:
    # int() converts text input to an integer.
    number = int(input("Enter a number: "))
    # Division is risky because the entered number may be zero.
    result = 100 / number
    print("Result:", result)
except ZeroDivisionError:
    # This block runs only when number is zero.
    print("Error: Division by zero is not allowed.")
except ValueError:
    # This block runs when the input cannot be converted to an integer.
    print("Error: Please enter a valid number.")
