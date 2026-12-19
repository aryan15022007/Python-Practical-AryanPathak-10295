


class BankAccount:

    total_accounts = 0
    interest_rate = 5.0

    def __init__(self, acc_no, balance):
        self.__balance = balance
        self._account_no = acc_no
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account(acc_no):
        return acc_no.isdigit() and len(acc_no) == 10

    @classmethod
    def update_interest(cls, rate):
        cls.interest_rate = rate

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid amount.")
            return

        self.__balance += amount
        self.history.append("Deposited: " + str(amount))
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount.")
        elif amount > self.__balance:
            print("Insufficient balance.")
        else:
            self.__balance -= amount
            self.history.append("Withdrawn: " + str(amount))
            print("Withdrawal successful.")

    def transfer(self, other, amount):
        if amount <= 0 or amount > self.__balance:
            print("Transfer failed.")
            return

        self.__balance -= amount
        other.__balance += amount

        self.history.append("Transferred: " + str(amount))
        other.history.append("Received: " + str(amount))

        print("Transfer successful.")

    def show_balance(self):
        print("Account:", self._account_no)
        print("Balance:", self.__balance)
        print("Interest rate:", self.interest_rate, "%")
        print("History:", self.history)


accounts = {}

while True:
    print("\n1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Show Account")
    print("6. Update Interest Rate")
    print("0. Exit")

    ch = input("Enter choice: ")

    if ch == "1":
        acc = input("Enter 10 digit account number: ")

        if not BankAccount.validate_account(acc):
            print("Invalid account number.")
        elif acc in accounts:
            print("Account already exists.")
        else:
            balance = float(input("Enter opening balance: "))
            if balance < 0:
                print("Balance cannot be negative.")
            else:
                accounts[acc] = BankAccount(acc, balance)
                print("Account created.")

    elif ch == "2":
        acc = input("Account number: ")
        if acc in accounts:
            amount = float(input("Amount: "))
            accounts[acc].deposit(amount)
        else:
            print("Account not found.")

    elif ch == "3":
        acc = input("Account number: ")
        if acc in accounts:
            amount = float(input("Amount: "))
            accounts[acc].withdraw(amount)
        else:
            print("Account not found.")

    elif ch == "4":
        a = input("Sender account: ")
        b = input("Receiver account: ")

        if a in accounts and b in accounts and a != b:
            amount = float(input("Amount: "))
            accounts[a].transfer(accounts[b], amount)
        else:
            print("Invalid accounts.")

    elif ch == "5":
        acc = input("Account number: ")
        if acc in accounts:
            accounts[acc].show_balance()
        else:
            print("Account not found.")

    elif ch == "6":
        rate = float(input("New interest rate: "))
        if rate >= 0:
            BankAccount.update_interest(rate)
            print("Interest rate updated.")
        else:
            print("Invalid rate.")

    elif ch == "0":
        break

    else:
        print("Invalid choice.")

print("Total accounts:", BankAccount.total_accounts)
