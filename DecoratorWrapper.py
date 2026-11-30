# Decorator example that runs code before and after the decorated function.
def deco_example(func):
    """Add code that runs before and after the decorated function."""
    def wrapper():
        # This message appears before the original function executes.
        print("Before")
        func()
        # This message appears after the original function executes.
        print("After")

    return wrapper


@deco_example
def greet():
    """Print a greeting to demonstrate decorator timing."""
    print("Hello World")


greet()
