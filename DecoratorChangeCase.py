# Decorator example that changes a function's returned text to uppercase.
def changecase(func):
    """Wrap a function and return its text in uppercase."""
    def myinner():
        # Convert the original function's returned string to uppercase.
        return func().upper()

    return myinner


@changecase
def my_function():
    """Return the text that the decorator will convert to uppercase."""
    return "Hello World"


@changecase
def another_function():
    """Return another text value for the uppercase decorator."""
    return "Bye Bye"


print(my_function())
print(another_function())
