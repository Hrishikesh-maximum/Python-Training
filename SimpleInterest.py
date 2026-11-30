# Calculate simple interest using principal, time, and a 7% default rate.
def simple_interest(principal, years, rate=7):
    """Calculate interest using principal, time in years, and rate."""
    return (principal * years * rate) / 100


principal = int(input("Enter principal amount: "))
years = int(input("Enter number of years: "))
print("Simple interest:", simple_interest(principal, years))
