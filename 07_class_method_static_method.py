class Employee:
    company = "ABC Technologies"

    def __init__(self, name):
        self.name = name

    def show(self):
        print(self.name, "works at", Employee.company)

    @classmethod
    def change_company(cls, company):
        cls.company = company

    @staticmethod
    def is_workday(day):
        return day not in ("Saturday", "Sunday")


emp1 = Employee("Mohan")
emp2 = Employee("Akash")

emp1.show()
emp2.show()

Employee.change_company("XYZ Technologies")

emp1.show()
emp2.show()

print("Monday is a workday:", Employee.is_workday("Monday"))
print("Sunday is a workday:", Employee.is_workday("Sunday"))
