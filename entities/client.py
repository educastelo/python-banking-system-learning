# Python Banking System - Full-Stack Banking System Application in Python with Object-Oriented Programming
# Client Entity Module

# Defines the Client class
class Client:

    # Constructor method that initializes the class attributes
    def __init__(self, name: str, cpf: str):
        
        # Attribute to store the client's name
        self.name = name
        
        # Attribute to store the client's CPF (Brazilian tax ID)
        self.cpf = cpf
        
        # Empty list to store accounts associated with the client
        self.accounts = [] 

    # Method to add an account to the client's account list
    def add_account(self, account):
        
        # Inserts the account object into the accounts list
        self.accounts.append(account)

    # Special method that defines the string representation of the object
    def __str__(self):
        
        # Returns a formatted string with the client's name and CPF
        return f"Client: {self.name} (CPF: {self.cpf})"
