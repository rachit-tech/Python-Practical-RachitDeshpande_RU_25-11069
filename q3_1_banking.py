# Name: Rachit | Roll No: <YourRollNo> | Unit: 3 | Question: 3.1
# Multi-Account Banking Application

class BankAccount:
    total_accounts = 0          # class variables
    interest_rate = 4.0

    def __init__(self, acc_no, holder, opening=0.0):
        if not BankAccount.validate_account_number(acc_no):
            raise ValueError("Account number must be exactly 6 digits.")
        if opening < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._acc_no = acc_no           # protected
        self.holder = holder
        self.__balance = float(opening) # private
        self.history = []
        BankAccount.total_accounts += 1
        self.history.append(f"Account opened with {opening:.2f}")

    @property
    def acc_no(self):
        return self._acc_no

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self.history.append(f"Deposited {amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance:      # overdraft protection
            raise ValueError("Insufficient funds (overdraft not allowed).")
        self.__balance -= amount
        self.history.append(f"Withdrew {amount:.2f}")

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history[-1] = f"Transferred {amount:.2f} to {other.acc_no}"
        other.history[-1] = f"Received {amount:.2f} from {self.acc_no}"

    @classmethod
    def update_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(acc_no):
        return isinstance(acc_no, str) and acc_no.isdigit() and len(acc_no) == 6

    def __str__(self):
        return f"[{self._acc_no}] {self.holder}: balance {self.__balance:.2f}"

def find(accounts, prompt):
    acc = accounts.get(input(prompt).strip())
    if acc is None:
        raise ValueError("Account not found.")
    return acc

def main():
    accounts = {}
    while True:
        print(f"\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Statement 6.Set interest rate "
              f"7.List 0.Exit   (accounts: {BankAccount.total_accounts}, rate: {BankAccount.interest_rate}%)")
        ch = input("Choose: ").strip()
        try:
            if ch == "1":
                no = input("6-digit account no: ").strip()
                name = input("Holder name: ").strip()
                opening = float(input("Opening balance: "))
                if no in accounts:
                    raise ValueError("Account already exists.")
                accounts[no] = BankAccount(no, name, opening)
                print("Created:", accounts[no])
            elif ch == "2":
                acc = find(accounts, "Account no: ")
                acc.deposit(float(input("Amount: ")))
                print(acc)
            elif ch == "3":
                acc = find(accounts, "Account no: ")
                acc.withdraw(float(input("Amount: ")))
                print(acc)
            elif ch == "4":
                src = find(accounts, "From account: ")
                dst = find(accounts, "To account: ")
                src.transfer(dst, float(input("Amount: ")))
                print(src); print(dst)
            elif ch == "5":
                acc = find(accounts, "Account no: ")
                print(acc)
                for line in acc.history:
                    print("  -", line)
            elif ch == "6":
                BankAccount.update_interest_rate(float(input("New rate %: ")))
            elif ch == "7":
                for a in accounts.values():
                    print(a)
            elif ch == "0":
                break
            else:
                print("Invalid choice.")
        except ValueError as e:
            print("Error:", e)

if __name__ == "__main__":
    main()
