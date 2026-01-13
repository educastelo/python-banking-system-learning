# Python Banking System - Full-Stack Banking System Application in Python with Object-Oriented Programming
# Module that defines the Account classes (Abstract, Checking, and Savings).

# Imports the abstract base class and decorator for abstract methods
from abc import ABC, abstractmethod

# Imports the datetime class to record transaction date and time
from datetime import datetime

# Imports custom exception for insufficient balance
from utils.exceptions import InsufficientBalanceError

# Defines the abstract Account class, which serves as a base for other account types
class Account(ABC):
    
    """
    Abstract base class for bank accounts.
    Demonstrates Inheritance and Encapsulation.
    """

    # Class attribute that counts how many accounts have been created
    _total_accounts = 0

    # Class constructor
    def __init__(self, number: int, client):
        
        # Account number (protected attribute)
        self._number = number
        
        # Account balance, initialized at 0.0 (protected attribute)
        self._balance = 0.0
        
        # Reference to the account owner client
        self._client = client
        
        # List to store transaction history
        self._history = []
        
        # Increments the total number of accounts created
        Account._total_accounts += 1

    # Property to access the balance in a controlled manner
    @property
    def balance(self):

        """Getter for the balance, allowing controlled access."""
        return self._balance

    # Class method to query the total number of accounts
    @classmethod
    def get_total_accounts(cls):

        """Class method to get the total number of accounts created."""

        return cls._total_accounts

    # Method to perform deposits
    def deposit(self, amount: float):

        # Adds an amount to the account balance.
        if amount > 0:

            # Increments the balance
            self._balance += amount

            # Records the transaction in the history with date and time
            self._history.append((datetime.now(), f"Deposit of ${amount:.2f}"))
            print(f"Deposit of ${amount:.2f} completed successfully.")
        
        else:
            
            print("Invalid deposit amount.")

    # Abstract method that must be implemented by subclasses
    @abstractmethod
    def withdraw(self, amount: float):

        """Abstract method to withdraw an amount. Must be implemented by subclasses."""

        pass

    # Method to display the account statement
    def statement(self):

        """Displays the account statement."""
        print(f"\n--- Account Statement Nº {self._number} ---")
        print(f"Client: {self._client.name}")
        print(f"Current balance: ${self._balance:.2f}")
        print("Transaction history:")

        # If there are no recorded transactions
        if not self._history:
            print("No transactions recorded.")

        # Iterates through the history and displays each transaction
        for date, transaction in self._history:
            print(f"- {date.strftime('%d/%m/%Y %H:%M:%S')}: {transaction}")
        print("--------------------------------------\n")

# Defines the CheckingAccount subclass
class CheckingAccount(Account):

    """
    Subclass that represents a checking account.
    Demonstrates Polymorphism by overriding the withdraw method.
    """

    # Constructor with default overdraft limit
    def __init__(self, number: int, client, limit: float = 500.0):

        # Calls the base class constructor
        super().__init__(number, client)

        # Defines the overdraft limit
        self.limit = limit

    # Implementation of the withdraw method with overdraft
    def withdraw(self, amount: float):

        """Allows withdrawal using the account balance plus the limit (overdraft)."""

        if amount <= 0:
            print("Invalid withdrawal amount.")
            return

        # Calculates the available balance (balance + limit)
        available_balance = self._balance + self.limit

        # If the withdrawal amount exceeds the available balance
        if amount > available_balance:
            raise InsufficientBalanceError(available_balance, amount, "Insufficient balance and limit.")
        
        # Deducts the withdrawal amount from the balance
        self._balance -= amount

        # Records the transaction in the history
        self._history.append((datetime.now(), f"Withdrawal of ${amount:.2f}"))
        print(f"Withdrawal of ${amount:.2f} completed successfully.")

# Defines the SavingsAccount subclass
class SavingsAccount(Account):

    """Subclass that represents a savings account."""

    # Savings account constructor, inherits from the base constructor
    def __init__(self, number: int, client):
        super().__init__(number, client)

    # Implementation of the withdraw method with available balance only
    def withdraw(self, amount: float):

        # Allows withdrawal only if there is sufficient balance in the account.
        if amount <= 0:
            print("Invalid withdrawal amount.")
            return

        # Checks if there is sufficient balance
        if amount > self._balance:
            raise InsufficientBalanceError(self._balance, amount)
            
        # Deducts the amount from the balance
        self._balance -= amount
        
        # Records the transaction in the history
        self._history.append((datetime.now(), f"Withdrawal of ${amount:.2f}"))
        print(f"Withdrawal of ${amount:.2f} completed successfully.")
