#Q11.Create a class Engine with attribute power.
#Create a class Car that has an Engine object.
#Display car and engine details.

class Engine:
    def __init__(self,power):
        self._power=power

    def print_details(self):
        print(f"Power Of Engine is {self._power}")

class Car:
    def __init__(self,brand,model,engine):
        self._brand=brand
        self._model=model
        self._engine = engine

    def display_details(self):
        print(f"Brand is : {self._brand}")
        print(f"Model is : {self._model}")
        self._engine.print_details()


e1 = Engine("150 HP")
c1 = Car("Toyota", "Corolla", e1)
c1.display_details()