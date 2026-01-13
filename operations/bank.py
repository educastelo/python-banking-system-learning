# Python Banking System - Full-Stack Banking System Application in Python with Object-Oriented Programming
# Module that defines the main Bank class, which manages clients and accounts.

# Imports the Client class
from entities.client import Client

# Imports the base Account class and its subclasses (Checking and Savings)
from entities.account import Account, CheckingAccount, SavingsAccount

# Imports custom exception for non-existent account
from utils.exceptions import AccountNotFoundError

# Defines the Bank class
class Bank:

    """
    Class that manages bank operations.
    Demonstrates Composition, as it "has" clients and accounts.
    """

    # Bank class constructor
    def __init__(self, name: str):

        # Bank name
        self.name = name
        
        # Dictionary of clients (key: CPF, value: Client object)
        self._clients = {}
        
        # Dictionary of accounts (key: account number, value: Account object)
        self._accounts = {}

    # Method to add a new client to the bank
    def add_client(self, name: str, cpf: str) -> Client:
        
        """Creates and adds a new client to the bank."""
        
        # Checks if a client with the same CPF already exists
        if cpf in self._clients:
            print("Error: Client with this CPF already registered.")
            return self._clients[cpf]
        
        # Creates Client object and adds it to the dictionary
        new_client = Client(name, cpf)
        self._clients[cpf] = new_client

        print(f"Client {name} added successfully!")
        
        return new_client

    # Method to create an account for a client
    def create_account(self, client: Client, account_type: str) -> Account:
        
        """Creates a new account for an existing client."""
        
        # The new account number will be based on the total number of accounts + 1
        account_number = Account.get_total_accounts() + 1
        
        # Creates checking account if the specified type is "checking"
        if account_type.lower() == 'checking':
            new_account = CheckingAccount(account_number, client)
        
        # Creates savings account if the specified type is "savings"
        elif account_type.lower() == 'savings':
            new_account = SavingsAccount(account_number, client)
        
        # If the type is not valid
        else:
            print("Invalid account type. Choose 'checking' or 'savings'.")
            return None

        # Adds the account to the accounts dictionary
        self._accounts[account_number] = new_account
        
        # Associates the account with the client
        client.add_account(new_account)
        print(f"{account_type.capitalize()} account nº {account_number} created for client {client.name}.")

        return new_account

    # Method to search for an account by number
    def find_account(self, account_number: int) -> Account:
        
        """Searches for an account by its number."""
        
        # Tries to retrieve the account from the dictionary
        account = self._accounts.get(account_number)
        
        # If not found, raises custom exception
        if not account:
            raise AccountNotFoundError(account_number)
        return account
