from datetime import datetime
import uuid


class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")

    def to_dict(self):
        return {
            "name": self.name,
            "email": self.email
        }
    @classmethod
    def from_dict(cls,data):
        """Rebuild a User object from a dictionary."""
        return cls(
            name=data["name"],
            email=data["email"]
        )
   

class Account:
    def __init__(self, account_number, owner, balance=0.0):
        self.account_number = account_number
        self.owner = owner
        self.balance = balance
        self.transactions = []

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Balance cannot be negative.")
        self._balance = value

    def display(self):
        print(f"Account Number: {self.account_number}")
        print(f"Owner Name: {self.owner.name}")
        print(f"Balance: {self.balance}")

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")

        self.balance += amount

        transaction = Transaction(
            transaction_type="deposit",
            amount=amount,
            account=self
        )

        self.transactions.append(transaction)
        print("Amount deposited successfully.")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")

        if amount > self.balance:
            raise ValueError("Insufficient balance.")

        self.balance -= amount

        transaction = Transaction(
            transaction_type="withdrawal",
            amount=amount,
            account=self
        )

        self.transactions.append(transaction)
        print("Amount withdrawn successfully.")

    def get_transactions(self):
        return self.transactions

    def display_transactions(self):
        if not self.transactions:
            print("No transactions found.")
            return

        for transaction in self.transactions:
            transaction.display()
            print("-" * 40)


    def to_dict(self):
        return {
            "account_type": self.__class__.__name__,
            "account_number": self.account_number,
            "owner": self.owner.to_dict(),
            "balance": self.balance,
            "transactions":list(t.to_dict() for t in self.transactions)
        }
    @classmethod
    def from_dict(cls,data):
        """Rebuild an Account object from a dictionary, including owner and transactions."""
        owner=User.from_dict(data["owner"])
        account=cls(
            data["account_number"],
            owner=owner,
            balance=data["balance"]
            
        )
        for Transaction_data in data["transactions"]:
            transaction=Transaction.from_dict(
                Transaction_data,
                account=account
            )
            account.transactions.append(transaction)
        return account
    
            
        
            

        


class Bank:
    def __init__(self, bank_name):
        self.bank_name = bank_name
        self.accounts = []

    def search_account(self, account_number):
        """Search for an account in the bank by its account number."""
        for account in self.accounts:
            if account.account_number == account_number:
                return account
        return None

    def add_account(self, account):
        if self.search_account(account.account_number):
            raise ValueError("Account already exists")
        self.accounts.append(account)
        print("Account added successfully")

    def display_all_accounts(self):
        if not self.accounts:
            print("No accounts found.")
            return

        for account in self.accounts:
            account.display()
            print("-" * 40)
    def transfer_amount(self,from_account_number,to_account_number,amount):
        sender_account=self.search_account(from_account_number)
        receiver_account=self.search_account(to_account_number)
        if sender_account is None:
            raise ValueError("Sender account not found")
        if receiver_account is None:
            raise ValueError("Receiver account not found")
        if amount<=0:
            raise ValueError("Amount must be greater than zero")
        if sender_account.balance<amount:
            raise ValueError("Insufficient balance")
        sender_account.withdraw(amount)
        receiver_account.deposit(amount)
        print(f"Amount[{amount}] transferred successfully from [{sender_account.owner.name}] to [{receiver_account.owner.name}]")
       
       
    
    def to_dict(self):
        """Convert Bank and all its Accounts into a dictionary format."""
        return {
            "bank_name": self.bank_name,
            "accounts":list(a.to_dict() for a in self.accounts)
        }
    @classmethod
    def from_dict(cls,data):
        """Rebuild a Bank object and all nested Account/Subclass objects from a dictionary."""
        bank=cls(data["bank_name"])
    
        for account_data in data["accounts"]:
            #account=Account.from_dict(account_data)
            if account_data["account_type"] == "SavingsAccount":
                account = SavingsAccount.from_dict(account_data)
            elif account_data["account_type"] == "CurrentAccount":
                account = CurrentAccount.from_dict(account_data)
            else:
                account = Account.from_dict(account_data)
            bank.add_account(account)
        return bank


class SavingsAccount(Account):
    def __init__(self, account_number, owner, balance, interest_rate):
        super().__init__(account_number, owner, balance)
        self.interest_rate = interest_rate

    def display(self):
        super().display()
        print(f"Interest Rate: {self.interest_rate}")
    def apply_interest(self):
        interest_amount=self.balance*self.interest_rate
        if interest_amount>0:
            self.deposit(interest_amount)
            print(f"Interest[{interest_amount}] applied successfully")
        else:
            print("No interest to apply (zero balance or zero rate).")

    def to_dict(self):
      data=super().to_dict()
      data["interest_rate"]=self.interest_rate
      return data
    
    @classmethod
    def from_dict(cls,data):
        owner=User.from_dict(data["owner"])
        account=cls(
            data["account_number"],
            owner=owner,
            balance=data["balance"],
            interest_rate=data["interest_rate"]
        )
        for transaction_data in data["transactions"]:
            transaction=Transaction.from_dict(
                transaction_data,
                account=account
            )
            account.transactions.append(transaction)
        return account
       
      
   


class CurrentAccount(Account):
    def __init__(self, account_number, owner, balance, overdraft_limit):
        super().__init__(account_number, owner, balance)
        self.overdraft_limit = overdraft_limit

    def display(self):
        super().display()
        print(f"Overdraft Limit: {self.overdraft_limit}")
    def to_dict(self):
        data=super().to_dict()
        data["overdraft_limit"]=self.overdraft_limit
        return data
    
    @classmethod
    def from_dict(cls,data):
        owner=User.from_dict(data["owner"])
        account=cls(
            data["account_number"],
            owner=owner,
            balance=data["balance"],
            overdraft_limit=data["overdraft_limit"]
        )
        for transaction_data in data["transactions"]:
            transaction=Transaction.from_dict(
                transaction_data,
                account=account
            )
            account.transactions.append(transaction)
        return account
        
            
        
        
    
   


class Transaction:
    def __init__(
        self,
        transaction_type,
        amount,
        account,
        transaction_id=None,
        timestamp=None
    ):

        if not self.validate_transaction(transaction_type):
            raise ValueError("Invalid transaction type.")

        self.account = account
        self.transaction_type = transaction_type
        self.amount = amount

        self.transaction_id = (
            str(uuid.uuid4())
            if transaction_id is None
            else transaction_id
        )

        self.timestamp = (
            datetime.now().isoformat()
            if timestamp is None
            else timestamp
        )

    def display(self):
        print(f"Transaction ID: {self.transaction_id}")
        print(f"Account Number: {self.account.account_number}")
        print(f"Transaction Type: {self.transaction_type}")
        print(f"Amount: {self.amount}")
        print(f"Timestamp: {self.timestamp}")

    def to_dict(self):
        return {
            "transaction_id": self.transaction_id,
            "account_number": self.account.account_number,
            "transaction_type": self.transaction_type,
            "amount": self.amount,
            "timestamp": self.timestamp
        }

    @staticmethod
    def validate_transaction(transaction_type):
        return transaction_type in ["deposit", "withdrawal"]

    @classmethod
    def from_dict(cls, data, account):
        return cls(
            transaction_type=data["transaction_type"],
            amount=data["amount"],
            account=account,
            transaction_id=data["transaction_id"],
            timestamp=data["timestamp"]
        )