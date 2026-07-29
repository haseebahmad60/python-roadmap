class User:
    def __init__(self,name,email):
        self.name=name
        self.email=email
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
    def to_dict(self):
        return {
            "name":self.name,
            "email":self.email
        }


class Account:
    def __init__(self,account_number,owner,_balance=0.0):
        self.account_number=account_number
        self.owner=owner
        self.balance=_balance

    def display(self):
        print(f"Account Number: {self.account_number}")
        print(f"Owner Name: {self.owner.name}")
        print(f"Balance: {self._balance}")

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self,value):
        if value<0:
            raise ValueError("balance cannot be negative")
        self._balance=value

    def deposit(self,value):
        if value<=0:
            raise ValueError("Cannot deposit negative or zero value")
        self.balance += value
        print("Amount Deposit")
    def withdraw(self,value):
        if value<=0:
            raise ValueError("Cannot withdraw negative or zero value")
        if value>self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= value
        print("Amount Withdraw")
    def to_dict(self):
        return {
            "account_number":self.account_number,
            "owner":self.owner.to_dict(),
            "balance":self.balance
        }

 

class Bank:
    def __init__(self,bank_name):
        self.bank_name=bank_name
        self.accounts=[]

    def add_account(self,account):
        self.accounts.append(account)
        
    def display_all_accounts(self):
        if not self.accounts:
            return "No accounts found"
        else:
            for account in self.accounts:
                account.display()
      

class SavingsAccount(Account):
    def __init__(self,account_number,owner,balance_info,interest_rate):
        super().__init__(account_number,owner,balance_info)
        self.interest_rate=interest_rate
    def display(self):
      super().display()
      print(f"Interest Rate: {self.interest_rate}")
class CurentAccount(Account):
    def __init__(self,account_number,owner,balance_info,overdraft_limit):
        super().__init__(account_number,owner,balance_info)
        self.overdraft_limit=overdraft_limit
    def display(self):
      super().display()
      print(f"Overdraft Limit: {self.overdraft_limit}")