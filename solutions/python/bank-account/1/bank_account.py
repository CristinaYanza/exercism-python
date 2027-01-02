"""Manage a bank account with deposits and withdrawals."""


class BankAccount:
    """Represent a bank account."""

    def __init__(self):
        """Initialize a closed bank account."""
        self.balance = None

    def get_balance(self):
        """Return the current account balance."""
        if self.balance is None:
            raise ValueError("account not open")

        return self.balance

    def open(self):
        """Open the account with an initial balance of zero."""
        if self.balance is not None:
            raise ValueError("account already open")

        self.balance = 0

    def deposit(self, amount):
        """Add a positive amount of money to the account."""
        if self.balance is None:
            raise ValueError("account not open")

        if amount <= 0:
            raise ValueError("amount must be greater than 0")

        self.balance += amount

    def withdraw(self, amount):
        """Remove money from the account."""
        if self.balance is None:
            raise ValueError("account not open")

        if amount <= 0:
            raise ValueError("amount must be greater than 0")

        if amount > self.balance:
            raise ValueError("amount must be less than balance")

        self.balance -= amount

    def close(self):
        """Close the account."""
        if self.balance is None:
            raise ValueError("account not open")

        self.balance = None
