class Bill:
    def __init__(self, amount):
        self.amount = amount

    def __add__(self, other):
        return Bill(self.amount + other.amount)

    def __str__(self):
        return str(self.amount)


food = Bill(250)
travel = Bill(100)
total = food + travel

print("Food:", food)
print("Travel:", travel)
print("Total:", total)
