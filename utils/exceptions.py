# Python Banking System - Full-Stack Banking System Application in Python with Object-Oriented Programming
# Module for custom application exceptions.

# Defines the exception for insufficient balance in withdrawal operations
class InsufficientBalanceError(Exception):

    """Exception raised when a withdrawal operation exceeds the available balance."""

    # Exception constructor
    def __init__(self, current_balance, withdrawal_amount, message="Insufficient balance to perform the withdrawal."):
        
        # Current account balance at the time of the error
        self.current_balance = current_balance
        
        # Requested withdrawal amount
        self.withdrawal_amount = withdrawal_amount
        
        # Detailed error message with current balance and withdrawal amount
        self.message = f"{message} Current balance: ${current_balance:.2f}, Withdrawal attempt: ${withdrawal_amount:.2f}"
        
        # Calls the Exception class constructor with the message
        super().__init__(self.message)

# Defines the exception for operations on non-existent accounts
class AccountNotFoundError(Exception):
    
    """Exception raised when trying to operate on an account that does not exist."""
    
    # Exception constructor
    def __init__(self, account_number, message="The specified account was not found."):
        
        # Account number that was not found
        self.account_number = account_number
        
        # Detailed error message with the account number
        self.message = f"{message} Account number: {account_number}"
        
        # Calls the Exception class constructor with the message
        super().__init__(self.message)
