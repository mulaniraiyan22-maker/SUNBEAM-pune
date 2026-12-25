#Q2.Create a class Car with attributes: brand and model.
#Add a method to display car details.

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display_details(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")

# Create an object of the Car class
c1 = Car("Toyota", "Corolla")

# Call the method to display details
c1.display_details()
