class Rectangle:
    def __init__(self, length, width):
        self.__length = length
        self.__width = width

    def print_details(self):
        print(f"Length : {self.__length}")
        print(f"Width : {self.__width}")

    def get_area(self):
        return self.__length * self.__width


r1 = Rectangle(10, 5)
r1.print_details()
print(f"Area : {r1.get_area()}")
