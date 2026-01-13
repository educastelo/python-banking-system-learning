# Python Banking System - Full-Stack Banking System Application in Python with Object-Oriented Programming
# Main Application Module

# Imports the Bank class responsible for managing clients and accounts
from operations.bank import Bank

# Imports custom exceptions used in the operation flow
from utils.exceptions import InsufficientBalanceError, AccountNotFoundError

# Function that displays the main application menu
def main_menu():

    print("\n--- Python Banking System - Digital Banking System ---\n")
    print("1. Add Client")
    print("2. Create Account")
    print("3. Access Account")
    print("4. Exit\n")

    # Returns the option entered by the user
    return input("Choose an option: ")

# Function that displays the menu of operations for a specific account
def account_menu(bank):

    try:

        # Requests the account number from the user
        account_number = int(input("Enter the account number: "))

        # Searches for the account in the bank; may raise an exception if it doesn't exist
        account = bank.find_account(account_number)
        
        # Loop of operations within the account
        while True:

            print(f"\n--- Operations for Account Nº {account._number} ---")
            print(f"Client: {account._client.name} | Balance: ${account.balance:.2f}")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. View Statement")
            print("4. Return to Main Menu")
            
            # Reads the user's option
            option = input("Choose an option: ")

            if option == '1':

                # Deposits amount into the account
                amount = float(input("Enter the deposit amount: "))
                account.deposit(amount)
            
            elif option == '2':
                
                # Tries to perform a withdrawal
                try:
                    
                    amount = float(input("Enter the withdrawal amount: "))
                    account.withdraw(amount)  # Polymorphism: depends on the account type
                
                except InsufficientBalanceError as e:
                    print(f"Operation error: {e}")
            
            elif option == '3':
                
                # Displays the account statement
                account.statement()
            
            elif option == '4':
                
                # Exits the account menu and returns to the main menu
                break
            
            else:
                print("Invalid option. Please try again.")

    # Exception if the account does not exist
    except AccountNotFoundError as e:
        print(f"Error: {e}")
    
    # Exception for invalid inputs (non-numeric)
    except ValueError:
        print("Error: Invalid input. Please enter a number.")

# Main function that controls the system flow
def main():
    
    # Creates the Bank object
    bank = Bank("Digital Bank")

    # Main system loop
    while True:

        option = main_menu()

        if option == '1':
            
            # Adds a new client
            name = input("Enter the client's name: ")
            cpf = input("Enter the client's CPF: ")
            bank.add_client(name, cpf)
        
        elif option == '2':
            
            # Creates a new account linked to an existing client
            cpf = input("Enter the client's CPF to link the account: ")
            client = bank._clients.get(cpf)
            
            if client:

                account_type = input("Enter the account type (checking/savings): ")
                bank.create_account(client, account_type)
            
            else:
                print("Client not found. Please register the client first.")

        elif option == '3':

            # Opens the operations menu for an account
            account_menu(bank)
            
        elif option == '4':

            # Terminates the program
            print("\nThank you for using our system. Goodbye!\n")
            break
        
        else:

            print("\nInvalid option. Please try again.\n")

# Application entry point
if __name__ == "__main__":
    main()
