# Name: Anushka Saraf
# Roll Number: 10260
# Unit: 3
# Question Number: 3.1
# Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04  # 4% annual interest rate.

    def __init__(self, account_number, holder_name, opening_balance=0.0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6 to 12 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number  # Protected by convention.
        self.holder_name = holder_name
        self.__balance = float(opening_balance)  # Name-mangled private attribute.
        self.transaction_history = [f"Account opened with Rs. {opening_balance:.2f}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6 <= len(number) <= 12

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = new_rate

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be greater than zero.")
        self.__balance += amount
        self.transaction_history.append(f"Deposited Rs. {amount:.2f}")
        return self.__balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be greater than zero.")
        if amount > self.__balance:
            raise ValueError("Insufficient balance. Overdraft is not allowed.")
        self.__balance -= amount
        self.transaction_history.append(f"Withdrew Rs. {amount:.2f}")
        return self.__balance

    def transfer(self, other_account, amount):
        self.withdraw(amount)
        other_account.deposit(amount)
        self.transaction_history.append(f"Transferred Rs. {amount:.2f} to {other_account._account_number}")
        other_account.transaction_history.append(f"Received Rs. {amount:.2f} from {self._account_number}")

    def display(self):
        print(f"Account: {self._account_number} | Holder: {self.holder_name} | Balance: Rs. {self.__balance:.2f}")

def main():
    accounts = {}
    while True:
        print("\n===== BANK MENU =====")
        print("1. Create account  2. Deposit  3. Withdraw")
        print("4. Transfer        5. Display account  6. Transaction history")
        print("7. Update interest rate  8. Show total accounts  0. Exit")
        choice = input("Enter choice: ").strip()
        try:
            if choice == "0":
                break
            elif choice == "1":
                number = input("Enter 6-12 digit account number: ").strip()
                name = input("Enter account holder name: ").strip()
                balance = float(input("Opening balance: "))
                if number in accounts:
                    print("Account already exists.")
                    continue
                accounts[number] = BankAccount(number, name, balance)
                print("Account created.")
            elif choice in {"2", "3"}:
                number = input("Account number: ").strip()
                account = accounts[number]
                amount = float(input("Amount: "))
                account.deposit(amount) if choice == "2" else account.withdraw(amount)
                print("Transaction successful.")
            elif choice == "4":
                sender = accounts[input("Sender account number: ").strip()]
                receiver = accounts[input("Receiver account number: ").strip()]
                amount = float(input("Transfer amount: "))
                sender.transfer(receiver, amount)
                print("Transfer successful.")
            elif choice == "5":
                accounts[input("Account number: ").strip()].display()
            elif choice == "6":
                account = accounts[input("Account number: ").strip()]
                print("\n".join(account.transaction_history))
            elif choice == "7":
                rate = float(input("New annual interest rate (e.g. 0.05 for 5%): "))
                BankAccount.update_interest_rate(rate)
                print("Interest rate updated.")
            elif choice == "8":
                print("Total accounts:", BankAccount.total_accounts)
                print("Current interest rate:", BankAccount.interest_rate)
            else:
                print("Invalid choice.")
        except (ValueError, KeyError) as error:
            print("Error:", error)

if __name__ == "__main__":
    main()
