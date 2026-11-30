# Functions for maintaining a bank balance with a minimum-balance rule.
MIN_BALANCE = 5000
balance = 10000


def withdraw(amount):
    """Withdraw money if the amount keeps the balance above the minimum."""
    # global allows this function to update the module-level balance.
    global balance
    # Reject the withdrawal before changing the balance.
    if balance - amount < MIN_BALANCE:
        return "Insufficient balance. Minimum balance must be maintained."

    balance -= amount
    return f"Withdrawal successful. New balance is: {balance}"


def deposit(amount):
    """Add an amount to the current balance."""
    global balance
    balance += amount
    return f"Deposit successful. New balance is: {balance}"


def check_balance():
    """Return the current account balance."""
    return f"Current balance is: {balance}"
