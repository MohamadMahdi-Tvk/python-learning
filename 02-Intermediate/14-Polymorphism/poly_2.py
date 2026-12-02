class Car:
    def move(self):
        raise NotImplementedError


class Benz(Car):
    def __init__(self, model):
        self.model = model

    def move(self):
        print(f"{self.model} is moving")


class BMW(Car):
    def __init__(self, model):
        self.model = model

    def move(self):
        print(f"{self.model} is moving")


class Lamborgini(Car):
    def __init__(self, model):
        self.model = model

    def move(self):
        print(f"{self.model} is moving")


sls = Benz('sls')
x4 = BMW('x4')
aventador = Lamborgini('Aventador')

sls.move()  # sls is moving
x4.move()  # x4 is moving
aventador.move()  # Aventador is moving
