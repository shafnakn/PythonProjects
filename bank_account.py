import json
import os


# -----------------------------
# Account Class
# -----------------------------
class Account:
    def __init__(self, account_number, holder_name, account_type, balance):
        self.account_number = account_number
        self.holder_name = holder_name
        self.account_type = account_type
        self.balance = balance

    # Display account details
    def display_details(self):
        print("\n-----------------------------")
        print("Account Number :", self.account_number)
        print("Holder Name    :", self.holder_name)
        print("Account Type   :", self.account_type)
        print("Balance        : ₹", self.balance)
        print("-----------------------------")

    # Convert object to dictionary
    def to_dict(self):
        return {
            "account_number": self.account_number,
            "holder_name": self.holder_name,
            "account_type": self.account_type,
            "balance": self.balance
        }


# -----------------------------
# Bank System Class
# -----------------------------
class BankSystem:
    def __init__(self):
        self.accounts = []
        self.file_name = "accounts.json"
        self.load_data()

    # Load data from file
    def load_data(self):
        try:
            if os.path.exists(self.file_name):
                with open(self.file_name, "r") as file:
                    data = json.load(file)

                    for acc in data:
                        account = Account(
                            acc["account_number"],
                            acc["holder_name"],
                            acc["account_type"],
                            acc["balance"]
                        )
                        self.accounts.append(account)

        except Exception as e:
            print("Error loading account data:", e)

    # Save data to file
    def save_data(self):
        try:
            data = [acc.to_dict() for acc in self.accounts]

            with open(self.file_name, "w") as file:
                json.dump(data, file, indent=4)

        except Exception as e:
            print("Error saving account data:", e)

    # Find account by account number
    def find_account(self, account_number):
        for acc in self.accounts:
            if acc.account_number == account_number:
                return acc
        return None

    # Create Account
    def create_account(self):
        try:
            account_number = input("Enter Account Number: ")

            if self.find_account(account_number):
                raise ValueError("Account number already exists!")

            holder_name = input("Enter Account Holder Name: ")
            account_type = input("Enter Account Type (Savings/Checking): ")

            balance = float(input("Enter Initial Balance: "))

            if balance < 0:
                raise ValueError("Balance cannot be negative!")

            account = Account(
                account_number,
                holder_name,
                account_type,
                balance
            )

            self.accounts.append(account)
            self.save_data()

            print("Account created successfully!")

        except ValueError as e:
            print("Error:", e)

    # Deposit Money
    def deposit(self):
        try:
            account_number = input("Enter Account Number: ")

            account = self.find_account(account_number)

            if account is None:
                raise Exception("Account not found!")

            amount = float(input("Enter Deposit Amount: "))

            if amount <= 0:
                raise ValueError("Amount must be greater than zero!")

            account.balance += amount

            self.save_data()

            print("Deposit successful!")
            print("Updated Balance: ₹", account.balance)

        except Exception as e:
            print("Error:", e)

    # Withdraw Money
    def withdraw(self):
        try:
            account_number = input("Enter Account Number: ")

            account = self.find_account(account_number)

            if account is None:
                raise Exception("Account not found!")

            amount = float(input("Enter Withdrawal Amount: "))

            if amount <= 0:
                raise ValueError("Amount must be greater than zero!")

            if amount > account.balance:
                raise Exception("Insufficient funds!")

            account.balance -= amount

            self.save_data()

            print("Withdrawal successful!")
            print("Remaining Balance: ₹", account.balance)

        except Exception as e:
            print("Error:", e)

    # Check Balance
    def check_balance(self):
        try:
            account_number = input("Enter Account Number: ")

            account = self.find_account(account_number)

            if account is None:
                raise Exception("Account not found!")

            print(f"Current Balance: ₹ {account.balance}")

        except Exception as e:
            print("Error:", e)

    # Display All Accounts
    def display_all_accounts(self):
        if not self.accounts:
            print("No accounts available.")
            return

        print("\n===== ALL ACCOUNTS =====")

        for account in self.accounts:
            account.display_details()


# -----------------------------
# Main Menu
# -----------------------------
def main():
    bank = BankSystem()

    while True:
        print("\n===== BANK ACCOUNT MANAGEMENT SYSTEM =====")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Display All Accounts")
        print("6. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                bank.create_account()

            elif choice == "2":
                bank.deposit()

            elif choice == "3":
                bank.withdraw()

            elif choice == "4":
                bank.check_balance()

            elif choice == "5":
                bank.display_all_accounts()

            elif choice == "6":
                bank.save_data()
                print("Thank you for using the system.")
                break

            else:
                raise ValueError("Invalid menu choice!")

        except ValueError as e:
            print("Error:", e)


# Program Entry Point
if __name__ == "__main__":
    main()