import json
from models import Bank,User,Account,SavingsAccount,CurrentAccount

class Storage:
    def save_bank(self, bank, filename):
        """Save a Bank object's dictionary representation to a JSON file."""
        import os
        parent_dir = os.path.dirname(filename)
        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)
        data = bank.to_dict()
        with open(filename, "w") as f:
            json.dump(data, f, indent=4)
    
    def load_bank(self, filename):
        """Load bank data from a JSON file and rebuild the Bank object."""
        try:
            with open(filename, "r") as f:
                data = json.load(f)
                if not isinstance(data, dict) or "bank_name" not in data:
                    print("Invalid bank data format. Returning new bank.")
                    return Bank("mybank")
                return Bank.from_dict(data)
        except FileNotFoundError:
            print("File not found.")
            return Bank("mybank")
        except json.JSONDecodeError:
            print("File is corrupted.")
            return Bank("mybank")

        

    
     