# Basic arithmetic functions for two numbers.
def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return the difference of two numbers."""
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b


def divide(a, b):
    """Return the quotient, or a message when dividing by zero."""
    # Check first because division by zero is invalid.
    if b == 0:
        return "Cannot divide by zero"
    return a / b


print("Sum:", add(10, 5))
print("Difference:", subtract(10, 5))
print("Product:", multiply(10, 5))
print("Quotient:", divide(10, 5))
