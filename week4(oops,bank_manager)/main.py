import os
from models import Bank, User, SavingsAccount, CurrentAccount, Account
from storage import Storage

def main():
    storage = Storage()
    file_path = os.path.join("data", "bank.json")
    
    print("--- Loading Bank Data ---")
    bank = storage.load_bank(file_path)
    
    if not bank.accounts:
        print("No existing accounts found. Initializing a new account...")
        # Create a new user and account
        user = User("Mohd Sairaj", "sairaj@gmail.com")
        account = SavingsAccount("SAIRAJ006", user, balance=1000.0, interest_rate=0.05)
        
        # Add to bank
        bank.add_account(account)
        
        # Initial deposit
        account.deposit(500.0)
    else:
        print("Existing accounts loaded successfully:")
        bank.display_all_accounts()
        
        # Perform a deposit on the first account to modify data
        first_account = bank.accounts[0]
        print(f"\nPerforming transaction on account {first_account.account_number}...")
        first_account.deposit(200.0)
        first_account.display_transactions()
        
    print("\n--- Saving Bank Data ---")
    storage.save_bank(bank, file_path)
    print("Bank data saved successfully. Try running the program again to see updated balances!")

if __name__ == "__main__":
    main()