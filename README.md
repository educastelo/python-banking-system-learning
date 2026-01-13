# Banking System - Python OOP Project

A full-stack banking system application built with Python using Object-Oriented Programming (OOP) principles. This project demonstrates key OOP concepts including inheritance, polymorphism, encapsulation, and composition.

## 📚 About This Project

This project was created for **educational purposes** as part of a Python programming course. It is based on the Python fundamentals course from **Data Science Academy**, adapted and translated to English for learning and portfolio purposes.

## 🎯 Project Objectives

- Demonstrate Object-Oriented Programming concepts in Python
- Implement a complete banking system with multiple account types
- Practice software architecture and code organization
- Learn exception handling and custom error classes

## 🏗️ Project Structure

```
python-banking-system-learning/
├── entities/
│   ├── __init__.py
│   ├── client.py          # Client entity class
│   └── account.py          # Account classes (Abstract, Checking, Savings)
├── operations/
│   ├── __init__.py
│   └── bank.py             # Bank class that manages clients and accounts
├── utils/
│   ├── __init__.py
│   └── exceptions.py       # Custom exception classes
├── main.py                 # Main application entry point
└── README.md
```

## 🔑 Key Features

### Account Types
- **Checking Account**: Allows withdrawals with overdraft limit (default: $500)
- **Savings Account**: Allows withdrawals only with available balance

### Banking Operations
- Add new clients
- Create accounts (checking or savings)
- Deposit money
- Withdraw money (with balance validation)
- View account statements with transaction history

### OOP Concepts Demonstrated

1. **Inheritance**: `CheckingAccount` and `SavingsAccount` inherit from abstract `Account` class
2. **Polymorphism**: Different `withdraw()` implementations for each account type
3. **Encapsulation**: Protected attributes (`_balance`, `_number`, `_client`, `_history`)
4. **Composition**: `Bank` class contains collections of `Client` and `Account` objects
5. **Abstraction**: Abstract base class `Account` with abstract methods

## 🚀 Getting Started

### Prerequisites

- Python 3.6 or higher

### Installation

1. Clone or download this repository
2. Navigate to the project directory:
   ```bash
   cd python-banking-system-learning
   ```

### Running the Application

Execute the main file:
```bash
python main.py
```

## 💻 Usage Example

```
--- Python Banking System - Digital Banking System ---

1. Add Client
2. Create Account
3. Access Account
4. Exit

Choose an option: 1
Enter the client's name: John Doe
Enter the client's CPF: 12345678900
Client John Doe added successfully!

Choose an option: 2
Enter the client's CPF to link the account: 12345678900
Enter the account type (checking/savings): checking
Checking account nº 1 created for client John Doe.

Choose an option: 3
Enter the account number: 1

--- Operations for Account Nº 1 ---
Client: John Doe | Balance: $0.00
1. Deposit
2. Withdraw
3. View Statement
4. Return to Main Menu

Choose an option: 1
Enter the deposit amount: 1000
Deposit of $1000.00 completed successfully.
```

## 📝 Code Structure

### Entities Module (`entities/`)

- **`client.py`**: Defines the `Client` class with name, CPF, and associated accounts
- **`account.py`**: Defines the abstract `Account` class and its implementations:
  - `Account` (abstract base class)
  - `CheckingAccount` (with overdraft limit)
  - `SavingsAccount` (balance-only withdrawals)

### Operations Module (`operations/`)

- **`bank.py`**: Main `Bank` class that manages:
  - Client registration
  - Account creation
  - Account lookup
  - Client-account relationships

### Utils Module (`utils/`)

- **`exceptions.py`**: Custom exception classes:
  - `InsufficientBalanceError`: Raised when withdrawal exceeds available balance
  - `AccountNotFoundError`: Raised when trying to access a non-existent account

## 🎓 Learning Outcomes

This project helps understand:
- Class design and inheritance hierarchies
- Abstract classes and methods
- Property decorators for controlled attribute access
- Exception handling and custom exceptions
- Code organization and modular architecture
- Python type hints and documentation strings

## ⚠️ Important Notes

- This is an **educational project** created for learning purposes
- The project uses CPF (Brazilian tax ID) as client identifier, but the system is designed to be adaptable
- Currency is displayed in dollars ($) for international compatibility
- No database persistence - all data is stored in memory during execution

## 📄 License

This project is created for educational purposes. Feel free to use it as a learning resource.

## 🙏 Acknowledgments

This project is based on the Python fundamentals course from **Data Science Academy**. The original course material was adapted, translated, and enhanced for educational purposes.

---

**Note**: This project was developed as part of a Python programming course and is intended for educational and portfolio purposes only.
