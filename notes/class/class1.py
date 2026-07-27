class Car:

    def drive(self):
        print("car is running")


class Bmw(Car):

    def model(self, model):
        self.model = model
    def speed(self):
        print("140 km/hr")

m4 = Bmw()

m4.drive()
m4.model(m4)
m4.speed()

