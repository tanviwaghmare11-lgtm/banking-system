"""Python Banking System using Object-Oriented Programming."""
from abc import ABC, abstractmethod
from datetime import datetime


class Account(ABC):
    """Abstract base class for all accounts."""

    def __init__(self, number, owner):
        self.number = number
        self.owner = owner
        self._balance = 0.0          # encapsulated data
        self._history = []

    @property
    def balance(self):
        return self._balance

    @abstractmethod
    def withdraw_limit(self):
        """Maximum amount that can be withdrawn now."""

    def deposit(self, amount):
        self._check(amount)
        self._balance += amount
        self._record("Deposit", amount)

    def withdraw(self, amount):
        self._check(amount)
        if amount > self.withdraw_limit():
            raise ValueError("Insufficient funds.")
        self._balance -= amount
        self._record("Withdraw", amount)

    def show_history(self):
        if not self._history:
            print("No transactions yet.")
        for line in self._history:
            print(line)

    @staticmethod
    def _check(amount):
        if not 0 < amount < float("inf"):
            raise ValueError("Amount must be a positive number.")

    def _record(self, kind, amount):
        time = datetime.now().strftime("%d-%m-%Y %H:%M")
        self._history.append(
            f"{time} | {kind}: {amount:.2f} | Balance: {self._balance:.2f}")


class SavingsAccount(Account):
    MIN_BALANCE = 500

    def withdraw_limit(self):
        return max(self._balance - self.MIN_BALANCE, 0)


class CurrentAccount(Account):
    OVERDRAFT = 5000

    def withdraw_limit(self):
        return self._balance + self.OVERDRAFT


class Bank:
    """Creates and finds accounts."""

    def __init__(self):
        self._accounts = {}
        self._next_number = 1001

    def create_account(self, owner, kind):
        types = {"1": SavingsAccount, "2": CurrentAccount}
        if not owner or kind not in types:
            raise ValueError("Enter a name and choose 1 or 2.")
        account = types[kind](self._next_number, owner)
        self._accounts[account.number] = account
        self._next_number += 1
        return account

    def find(self, number):
        if number not in self._accounts:
            raise ValueError("Account not found.")
        return self._accounts[number]


def main():
    bank = Bank()
    while True:
        print("\n1.Create  2.Deposit  3.Withdraw  4.History  0.Exit")
        choice = input("Choose: ").strip()
        if choice == "0":
            break
        try:
            if choice == "1":
                name = input("Name: ").strip()
                kind = input("1.Savings  2.Current: ").strip()
                account = bank.create_account(name, kind)
                print(f"Account created. Number: {account.number}")
            elif choice in ("2", "3", "4"):
                account = bank.find(int(input("Account number: ")))
                if choice == "4":
                    account.show_history()
                    continue
                amount = float(input("Amount: "))
                if choice == "2":
                    account.deposit(amount)
                else:
                    account.withdraw(amount)
                print(f"Done. Balance: {account.balance:.2f}")
            else:
                print("Invalid choice.")
        except ValueError as error:
            print("Error:", error)


if __name__ == "__main__":
    main()