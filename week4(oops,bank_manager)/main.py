import os
from models import Bank, User, SavingsAccount, CurrentAccount, Account
from storage import Storage

def main():
    storage = Storage()
    file_path = os.path.join("data", "bank.json")
    
    print("--- Loading Bank Data ---")
    bank = storage.load_bank(file_path)
    
    # If the bank is newly created or empty, initialize it with two different accounts
    if not bank.accounts:
        print("\nInitializing fresh bank data...")
        
        # User 1 and Savings Account
        user1 = User("Sample User", "sample@example.com")
        savings = SavingsAccount("SAV001", user1, balance=2000.0, interest_rate=0.05)
        bank.add_account(savings)
        
        # User 2 and Current Account
        user2 = User("Alice Smith", "alice@example.com")
        current = CurrentAccount("CUR002", user2, balance=500.0, overdraft_limit=300.0)
        bank.add_account(current)
        
        print("\nInitial Accounts Status:")
        bank.display_all_accounts()
    else:
        print("\nExisting accounts loaded successfully:")
        bank.display_all_accounts()
    
    # Get references to the accounts
    sav_account = bank.search_account("SAV001")
    cur_account = bank.search_account("CUR002")
    
    # Task 2: Testing Duplicate Account Number Protection
    print("\n--- Testing Duplicate Account Protection ---")
    try:
        duplicate_user = User("Imposter", "imposter@example.com")
        duplicate_account = Account("SAV001", duplicate_user, balance=100.0)
        bank.add_account(duplicate_account)
    except ValueError as e:
        print(f"Success: Correctly blocked duplicate account addition. Error message: '{e}'")

    # Task 3: Testing Transfers
    print("\n--- Testing Transfers ---")
    if sav_account and cur_account:
        print(f"Before Transfer:")
        print(f"  Sender (SAV001) Balance: {sav_account.balance}")
        print(f"  Receiver (CUR002) Balance: {cur_account.balance}")
        
        try:
            # Transfer 300 from SAV001 to CUR002
            bank.transfer_amount("SAV001", "CUR002", 300.0)
        except ValueError as e:
            print(f"Transfer failed: {e}")
            
        print(f"After Transfer:")
        print(f"  Sender (SAV001) Balance: {sav_account.balance}")
        print(f"  Receiver (CUR002) Balance: {cur_account.balance}")
    else:
        print("Required accounts for transfer test not found.")

    # Portfolio Challenge: Test Interest Calculation for SavingsAccount
    if sav_account and isinstance(sav_account, SavingsAccount):
        print("\n--- Testing Savings Account Interest ---")
        print(f"Savings Account Balance before Interest: {sav_account.balance}")
        sav_account.apply_interest()
        print(f"Savings Account Balance after Interest: {sav_account.balance}")

    # Display updated transaction histories
    print("\n--- Transaction History for SAV001 ---")
    if sav_account:
        sav_account.display_transactions()
        
    print("\n--- Transaction History for CUR002 ---")
    if cur_account:
        cur_account.display_transactions()
        
    print("\n--- Saving Bank Data ---")
    storage.save_bank(bank, file_path)
    print("Bank data saved successfully. Run the program again to confirm all values persist!")

if __name__ == "__main__":
    main()