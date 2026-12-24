# Bank Manager

An object-oriented Python learning project that models users, bank accounts, transfers, and transaction history. Data is serialized to JSON so the object graph can be rebuilt between runs.

This is a domain-modeling exercise, not real banking software.

## Features

- Models users and accounts with separate classes
- Supports base, savings, and current account types
- Records deposits, withdrawals, and transfers as transactions
- Uses UUIDs for transaction identifiers and ISO-formatted timestamps
- Prevents duplicate account numbers and invalid transaction amounts
- Saves and loads nested objects through `to_dict` and `from_dict` methods

## Project structure

```text
|-- main.py          # Demonstration flow
|-- models.py        # User, account, bank, and transaction classes
|-- storage.py       # JSON persistence
|-- data/bank.json   # Example persisted state
|-- notes.txt        # OOP learning notes
`-- requirements.txt # Standard-library note
```

## Run it

From this directory:

```powershell
python main.py
```

The current entry point runs a demonstration flow rather than an interactive menu.

## Concepts demonstrated

- Classes, constructors, properties, and validation
- Inheritance for savings and current accounts
- Composition between banks, accounts, owners, and transactions
- Class and static methods
- Serialization and deserialization of nested objects
- JSON file handling and recovery from missing or invalid files

## Limitations

- It is an educational simulation with no authentication or real financial controls.
- Currency values are represented with regular numeric types rather than a dedicated money model.
- JSON storage is suitable for this exercise, not concurrent multi-user access.
- The project does not yet include automated tests or an interactive CLI.
