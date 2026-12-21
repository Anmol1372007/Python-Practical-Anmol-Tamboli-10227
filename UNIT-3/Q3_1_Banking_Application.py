
# Name: Anmol Tamboli
# Roll No: RU-25-10227
# Unit: 3
# Question: 3.1 - Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 5

    def __init__(self, acc_no, name, balance=0):
        self.acc_no = acc_no
        self.name = name
        self.__balance = balance
        self.history = []
        BankAccount.total_accounts += 1

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited: " + str(amount))
            print("Deposit Successful!")
        else:
            print("Invalid Amount!")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdrawn: " + str(amount))
            print("Withdrawal Successful!")
        else:
            print("Insufficient Balance!")

    def transfer(self, other, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transferred: " + str(amount))
            other.history.append("Received: " + str(amount))
            print("Transfer Successful!")
        else:
            print("Transfer Failed!")

    def show_balance(self):
        print("Balance:", self.__balance)

    @classmethod
    def update_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def validate(acc_no):
        return acc_no.isdigit() and len(acc_no) == 10


accounts = {}

while True:
    print("\n===== BANKING SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check Balance")
    print("6. Show History")
    print("7. Update Interest Rate")
    print("8. Total Accounts")
    print("9. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        acc = input("Enter 10 digit account number: ")

        if BankAccount.validate(acc) and acc not in accounts:
            name = input("Enter name: ")
            accounts[acc] = BankAccount(acc, name)
            print("Account Created!")
        else:
            print("Invalid or Duplicate Account Number!")

    elif choice in ["2", "3", "5", "6"]:
        acc = input("Enter account number: ")

        if acc not in accounts:
            print("Account Not Found!")
            continue

        obj = accounts[acc]

        if choice == "2":
            obj.deposit(float(input("Enter amount: ")))
        elif choice == "3":
            obj.withdraw(float(input("Enter amount: ")))
        elif choice == "5":
            obj.show_balance()
        else:
            print("History:", obj.history)

    elif choice == "4":
        a = input("Sender account: ")
        b = input("Receiver account: ")

        if a in accounts and b in accounts:
            amount = float(input("Enter amount: "))
            accounts[a].transfer(accounts[b], amount)
        else:
            print("Account Not Found!")

    elif choice == "7":
        rate = float(input("Enter new interest rate: "))
        BankAccount.update_rate(rate)
        print("Interest Rate Updated!")

    elif choice == "8":
        print("Total Accounts:", BankAccount.total_accounts)

    elif choice == "9":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
