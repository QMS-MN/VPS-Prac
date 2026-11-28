class BankAccount:

    def __init__(self, balance):
        self.__balance = balance  # Private variable

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient balance")

    def get_balance(self):
        return self.__balance


# Create object
account = BankAccount(10000)

account.deposit(5000)
account.withdraw(2000)

print("Balance:", account.get_balance())
