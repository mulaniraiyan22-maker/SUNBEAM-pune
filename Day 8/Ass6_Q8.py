#Q8.Create a class Temperature with a Celsius value.
#Add a method to convert it to Fahrenheit.

class Temp:
    def __init__(self, celsius):
        self._celsius = celsius

    def print_details(self):
        print(f"Temperature in Celsius is : {self._celsius}")

    def to_far(self):
        self._faren = (self._celsius * 9 / 5) + 32
        print(f"{self._celsius} In Farenhite is {self._faren}")


c1 = Temp(37)
c1.print_details()
c1.to_far()
