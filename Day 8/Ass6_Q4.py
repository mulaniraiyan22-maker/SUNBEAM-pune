#Q4.Create a class Circle with radius.
#Add a method to calculate the area.

class circle:
    def __init__(self, radius):
        self.__radius = radius

    def print_details(self):
        print(f"Radius : {self.__radius}")

    def get_area(self):
        return 3.14*self.__radius * self.__radius


r1 = circle(10)
r1.print_details()
print(f"Area Of Circle is : {r1.get_area()}")