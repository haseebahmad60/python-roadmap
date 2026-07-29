from models import User, Account, SavingsAccount, CurentAccount

def test_bank_system():
    print("--- Initializing Users and Accounts ---")
    user = User("Mohd Sairaj", "sairaj@gmail.com")
    
    # 1. Create account and read balance via property
    print("\n1. Testing Account Creation & Reading Balance:")
    account = Account("SAIRAJ006", user, 1000.0)
    print(f"Account Owner: {account.owner.name}")
    print(f"Initial Balance (Property): {account.balance}")

    # 2. Deposit a valid amount
    print("\n2. Testing Valid Deposit:")
    account.deposit(500.0)
    print(f"Balance after depositing 500: {account.balance}")

    # 3. Withdraw a valid amount
    print("\n3. Testing Valid Withdrawal:")
    account.withdraw(300.0)
    print(f"Balance after withdrawing 300: {account.balance}")

    # 4. Try depositing zero or negative
    print("\n4. Testing Invalid Deposit (zero/negative):")
    try:
        account.deposit(0)
    except ValueError as e:
        print(f"Caught expected error: {e}")
        
    try:
        account.deposit(-50)
    except ValueError as e:
        print(f"Caught expected error: {e}")

    # 5. Try withdrawing more than available balance
    print("\n5. Testing Invalid Withdrawal (overdraft):")
    try:
        account.withdraw(2000.0)
    except ValueError as e:
        print(f"Caught expected error: {e}")
    print(f"Balance remains: {account.balance}")

    # 6. Try assigning a negative balance directly
    print("\n6. Testing Direct Assignment of Negative Balance:")
    try:
        account.balance = -100.0
    except ValueError as e:
        print(f"Caught expected error: {e}")

    # 7. Print User and Account as dictionaries
    print("\n7. Testing Dictionary Conversion:")
    print("User Dictionary:")
    print(user.to_dict())
    print("Account Dictionary:")
    print(account.to_dict())

if __name__ == "__main__":
    test_bank_system()