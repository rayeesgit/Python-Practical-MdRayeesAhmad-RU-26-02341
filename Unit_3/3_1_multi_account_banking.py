# Name: Md Rayees Ahmad
# Roll Number: RU-26-02341
# Unit: Unit 3 - Object-Oriented Programming in Python
# Question Number: 3.1 - Multi-Account Banking Application

import re
from datetime import datetime


class BankAccount:
    total_accounts = 0
    interest_rate = 0.04  # 4% annual interest rate

    def __init__(self, account_number: str, holder_name: str, initial_balance: float = 0.0, overdraft_limit: float = 500.0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must match format 'ACC' followed by 4-8 digits (e.g., ACC1001).")
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        self._account_number = account_number
        self.holder_name = holder_name
        self.__balance = float(initial_balance)
        self.overdraft_limit = float(overdraft_limit)
        self.transactions: list[str] = []
        BankAccount.total_accounts += 1
        self._log(f"Account opened with balance Rs. {self.__balance:.2f}")

    def _log(self, message: str) -> None:
        stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transactions.append(f"[{stamp}] {message}")

    @property
    def balance(self) -> float:
        return self.__balance

    def deposit(self, amount: float) -> bool:
        if amount <= 0:
            print("Deposit amount must be positive.")
            return False
        self.__balance += amount
        self._log(f"Deposited Rs. {amount:.2f} | New Balance: Rs. {self.__balance:.2f}")
        return True

    def withdraw(self, amount: float) -> bool:
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False
        if amount > self.__balance + self.overdraft_limit:
            print(f"Denied: Exceeds overdraft limit (Max available: Rs. {self.__balance + self.overdraft_limit:.2f}).")
            return False
        self.__balance -= amount
        self._log(f"Withdrew Rs. {amount:.2f} | New Balance: Rs. {self.__balance:.2f}")
        return True

    def transfer(self, target: "BankAccount", amount: float) -> bool:
        if amount <= 0:
            print("Transfer amount must be positive.")
            return False
        if self.withdraw(amount):
            target.deposit(amount)
            self._log(f"Transferred Rs. {amount:.2f} to {target._account_number}")
            target._log(f"Received Rs. {amount:.2f} from {self._account_number}")
            return True
        return False

    def display_statement(self) -> None:
        print(f"\n--- Statement: {self._account_number} ({self.holder_name}) ---")
        print(f"Current Balance: Rs. {self.__balance:.2f} | Interest Rate: {BankAccount.interest_rate * 100:.2f}%")
        for entry in self.transactions:
            print(" ", entry)

    @classmethod
    def update_interest_rate(cls, new_rate: float) -> None:
        if new_rate < 0 or new_rate > 0.25:
            raise ValueError("Interest rate must be between 0% and 25% (0.0 to 0.25).")
        cls.interest_rate = new_rate

    @staticmethod
    def validate_account_number(acc_no: str) -> bool:
        return bool(re.fullmatch(r"ACC\d{4,8}", acc_no))


def main() -> None:
    accounts: dict[str, BankAccount] = {
        "ACC1001": BankAccount("ACC1001", "Md Rayees Ahmad", 5000.0),
        "ACC1002": BankAccount("ACC1002", "Hamza Jawed", 3500.0),
    }

    while True:
        print(f"\n=== Multi-Account Banking System (Total Accounts: {BankAccount.total_accounts}) ===")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw (with Overdraft Protection)")
        print("4. Transfer Between Accounts")
        print("5. View Account Statement")
        print("6. Update Bank Interest Rate (@classmethod)")
        print("0. Exit")

        choice = input("Enter choice (0-6): ").strip()

        if choice == "1":
            acc_no = input("Enter account number (e.g., ACC1003): ").strip().upper()
            if acc_no in accounts:
                print("Account already exists.")
                continue
            name = input("Enter account holder name: ").strip()
            bal = float(input("Enter initial deposit: ").strip())
            try:
                accounts[acc_no] = BankAccount(acc_no, name, bal)
                print(f"Account {acc_no} created successfully.")
            except ValueError as e:
                print("Error:", e)

        elif choice == "2":
            acc_no = input("Enter account number: ").strip().upper()
            if acc_no in accounts:
                amt = float(input("Enter deposit amount: ").strip())
                if accounts[acc_no].deposit(amt):
                    print(f"Deposited! Balance: Rs. {accounts[acc_no].balance:.2f}")
            else:
                print("Account not found.")

        elif choice == "3":
            acc_no = input("Enter account number: ").strip().upper()
            if acc_no in accounts:
                amt = float(input("Enter withdrawal amount: ").strip())
                if accounts[acc_no].withdraw(amt):
                    print(f"Withdrawn! Balance: Rs. {accounts[acc_no].balance:.2f}")
            else:
                print("Account not found.")

        elif choice == "4":
            src = input("From account number: ").strip().upper()
            dst = input("To account number: ").strip().upper()
            if src in accounts and dst in accounts and src != dst:
                amt = float(input("Enter transfer amount: ").strip())
                if accounts[src].transfer(accounts[dst], amt):
                    print("Transfer completed successfully.")
            else:
                print("Invalid source or destination account.")

        elif choice == "5":
            acc_no = input("Enter account number: ").strip().upper()
            if acc_no in accounts:
                accounts[acc_no].display_statement()
            else:
                print("Account not found.")

        elif choice == "6":
            new_rate = float(input("Enter new annual interest rate (e.g., 0.05 for 5%): ").strip())
            try:
                BankAccount.update_interest_rate(new_rate)
                print(f"Updated interest rate to {BankAccount.interest_rate * 100:.2f}%.")
            except ValueError as e:
                print("Error:", e)

        elif choice == "0":
            print("Thank you for using the Banking Application.")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
