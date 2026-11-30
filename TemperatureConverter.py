# Convert temperatures between Celsius and Fahrenheit.
def celsius_to_fahrenheit(celsius):
    """Convert a Celsius temperature to Fahrenheit."""
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit):
    """Convert a Fahrenheit temperature to Celsius."""
    return (fahrenheit - 32) * 5 / 9


print("Celsius to Fahrenheit:", celsius_to_fahrenheit(25))
print("Fahrenheit to Celsius:", fahrenheit_to_celsius(77))
