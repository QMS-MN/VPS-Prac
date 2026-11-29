class Father:
    def gardening(self):
        print("Father knows gardening")


class Mother:
    def cooking(self):
        print("Mother knows cooking")


class Child(Father, Mother):
    def coding(self):
        print("Child knows coding")


child = Child()
child.gardening()
child.cooking()
child.coding()
