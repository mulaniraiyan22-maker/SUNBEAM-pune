#Q20.Create a class Product with name and price.
#Create a class Order that contains multiple products.
#Add a method to calculate the total order amount.
class product:
    def __init__(self, name, price):
        self._name = name
        self._price = price

    def print_details(self):
        print(f"product Name is : {self._name}, Price is : {self._price}")


class order:
    def __init__(self, products):
        self._products = products

    def print_details(self):
        for i in self._products:
            i.print_details()

    def calculate_total(self):
        total = 0
        for i in self._products:
            total = total + i._price
        print(f"Total Price is : {total}")


i1 = product("Notebook", 50)
i2 = product("Pen", 10)
i3 = product("Bag", 500)

c1 = order([i1, i2, i3])
c1.print_details()
c1.calculate_total()
