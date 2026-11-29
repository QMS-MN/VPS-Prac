class Account:
    def __init__(self, holder, balance):
        self.holder = holder
        self.balance = balance

    def show_balance(self):
        print(self.holder, "balance:", self.balance)


class SavingsAccount(Account):
    def add_interest(self):
        self.balance = self.balance + (self.balance * 0.04)
        print(self.holder, "interest added")


class CurrentAccount(Account):
    def issue_cheque(self, amount):
        self.balance = self.balance - amount
        print(self.holder, "cheque issued for", amount)


savings = SavingsAccount("Mohan", 10000)
current = CurrentAccount("Akash", 25000)

savings.add_interest()
savings.show_balance()

current.issue_cheque(5000)
current.show_balance()
