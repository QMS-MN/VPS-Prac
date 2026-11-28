class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_annual_salary(self):
        return self.salary * 12

    def show_details(self):
        print(self.name, "-", self.salary, "- annual:", self.calculate_annual_salary())


class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

    def show_details(self):
        print(
            self.name,
            "-",
            self.salary,
            "- department:",
            self.department,
            "- annual:",
            self.calculate_annual_salary(),
        )


class Developer(Employee):
    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language

    def show_details(self):
        print(
            self.name,
            "-",
            self.salary,
            "- language:",
            self.language,
            "- annual:",
            self.calculate_annual_salary(),
        )


emp = Employee("Mohan", 50000)
mgr = Manager("Akash", 80000, "HR")
dev = Developer("Ravi", 70000, "Python")

emp.show_details()
mgr.show_details()
dev.show_details()
