class Vehicle:
    def fuel(self):
        print("Vehicle needs fuel")


class Car(Vehicle):
    def wheels(self):
        print("Car has 4 wheels")


class Electric:
    def battery(self):
        print("Electric system uses a battery")


class ElectricCar(Car, Electric):
    def show(self):
        self.fuel()
        self.wheels()
        self.battery()
        print("Electric car is ready")


tesla = ElectricCar()
tesla.show()
