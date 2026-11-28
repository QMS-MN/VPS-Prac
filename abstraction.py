from abc import ABC, abstractmethod


class Payment(ABC):
    def __init__(self, customer):
        self.customer = customer

    @abstractmethod
    def pay(self, amount):
        pass

    def receipt(self, amount, method):
        print(self.customer, "paid", amount, "using", method)


class CreditCard(Payment):
    def __init__(self, customer, card_number):
        super().__init__(customer)
        self.card_number = card_number

    def pay(self, amount):
        last_four = self.card_number[-4:]
        print("Charging card ending", last_four)
        self.receipt(amount, "Credit Card")


class UPI(Payment):
    def __init__(self, customer, upi_id):
        super().__init__(customer)
        self.upi_id = upi_id

    def pay(self, amount):
        print("Sending UPI request to", self.upi_id)
        self.receipt(amount, "UPI")


class Cash(Payment):
    def pay(self, amount):
        print("Collecting cash at the counter")
        self.receipt(amount, "Cash")


def checkout(payment, amount):
    payment.pay(amount)


card = CreditCard("Mohan", "4111111111111234")
upi = UPI("Akash", "akash@oksbi")
cash = Cash("Ravi")

checkout(card, 2500)
checkout(upi, 799)
checkout(cash, 150)

try:
    Payment("Guest")
except TypeError as error:
    print("Cannot create Payment directly:", error)
