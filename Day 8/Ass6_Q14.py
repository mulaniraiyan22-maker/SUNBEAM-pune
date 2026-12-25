#Q14.Create a class Battery with capacity.
#Create a class Mobile that contains a Battery object.
#Display mobile and battery details.

class Battery:
    def __init__(self, capacity):
        self._capacity = capacity

    def print_details(self):
        print(f"Battery Capacity is : {self._capacity}")


class Mobile:
    def __init__(self, brand, model, battery):
        self._brand = brand
        self._model = model
        self._battery = battery

    def display_details(self):
        print(f"Brand Name is : {self._brand}")
        print(f"Model Name is : {self._model}")
        self._battery.print_details()


b1 = Battery("5000 mAh")
m1 = Mobile("Samsung", "Galaxy S24", b1)
m1.display_details()

