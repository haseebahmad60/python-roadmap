# Bank Management System

A clean, robust, and professional Object-Oriented Python application implementing a complete Bank Management System with nested data structures and JSON persistence.

## Features

- **User Management**: Creating users with name and email.
- **Account Management**: Support for standard Accounts, `SavingsAccount` (with interest rate calculation), and `CurrentAccount` (with overdraft limit).
- **Core Operations**: Deposits, withdrawals, and balance querying with property setters/getters.
- **Funds Transfer**: Safe money transfers between accounts within the Bank, reusing withdrawal and deposit transaction logic.
- **Transaction History**: Tracks every deposit, withdrawal, and transfer with unique transaction IDs and ISO timestamps.
- **JSON Persistence**: Automatically saves and loads the complete Bank hierarchy (Bank -> Accounts -> Owner & Transactions) to and from `data/bank.json`.
- **Validation & Exception Handling**: Prevents negative balances, duplicate account numbers, invalid transaction amounts, and handles empty/corrupted/missing JSON files gracefully.

## Project Structure

```text
bank-management-system/
│
├── main.py          # Entry point and application test flow
├── models.py        # Object-Oriented classes (User, Account, SavingsAccount, CurrentAccount, Bank, Transaction)
├── storage.py       # Persistence logic (save_bank and load_bank)
├── requirements.txt # Project dependency specification (standard library only)
├── README.md        # Project documentation
│
└── data/
    └── bank.json    # JSON database storing state of the bank
```

## How to Run

To run the program, ensure you have Python 3 installed. Run the following command in your terminal:

```bash
python main.py
```

## Concepts Learned

- **Classes & Objects**: Defining blueprints for different domain entities.
- **Encapsulation**: Using properties and setters to protect internal state (e.g. balance constraints).
- **Inheritance**: Subclassing `SavingsAccount` and `CurrentAccount` from the base `Account` class.
- **Composition**: Storing `User` and `Transaction` instances inside `Account` instances.
- **Serialization & Deserialization**: Transforming nested Python objects into JSON structures and reconstructing them back from dictionaries using `@classmethod` factories.
- **Exception Handling**: Using custom validation and handling `FileNotFoundError` or `JSONDecodeError` to maintain application stability.

## Future Improvements

- Add a graphical user interface (GUI) or interactive terminal-based CLI menu.
- Integrate a relational database (SQLite/PostgreSQL) instead of JSON persistence.
- Implement security controls like multi-factor authentication (MFA) for user accounts.
