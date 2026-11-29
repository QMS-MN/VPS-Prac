class Vehicle:
    def start(self):
        print("Vehicle is starting")


class Car(Vehicle):
    def start(self):
        print("Car is starting with a key")


class Bike(Vehicle):
    def start(self):
        print("Bike is starting with a self-start")


vehicle = Vehicle()
car = Car()
bike = Bike()

vehicle.start()
car.start()
bike.start()
