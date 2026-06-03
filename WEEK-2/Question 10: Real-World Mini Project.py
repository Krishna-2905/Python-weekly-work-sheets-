class BankAccount:

    def __init__(self, account_number, account_holder_name, balance):
        self.account_number = account_number
        self.account_holder_name = account_holder_name
        self.balance = balance

    def deposit(self):
        amount = float(input("Enter Deposit Amount: "))
        self.balance += amount
        print("Amount Deposited Successfully")

    def withdraw(self):
        amount = float(input("Enter Withdrawal Amount: "))

        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawal Successful")
        else:
            print("Insufficient Balance")

    def check_balance(self):
        print("Current Balance:", self.balance)


account = BankAccount(101, "Krishna", 5000)

while True:

    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        account.deposit()

    elif choice == "2":
        account.withdraw()

    elif choice == "3":
        account.check_balance()

    elif choice == "4":
        print("Thank You")
        break

    else:
        print("Invalid Choice")