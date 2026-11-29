class Engine:
    def start(self):
        print("Engine started")


class Car:
    def __init__(self, brand):
        self.brand = brand
        self.engine = Engine()

    def drive(self):
        self.engine.start()
        print(self.brand, "is moving")


car = Car("BMW")
car.drive()
