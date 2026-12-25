#Q17. Create a class Item with name and price.
#Create a class Cart that contains multiple items.
#Add a method to calculate total price.

class Item:
    def __init__(self, name, price):
        self._name = name
        self._price = price

    def print_details(self):
        print(f"Item Name is : {self._name}, Price is : {self._price}")


class Cart:
    def __init__(self, items):
        self._items = items

    def print_details(self):
        for i in self._items:
            i.print_details()

    def calculate_total(self):
        total = 0
        for i in self._items:
            total = total + i._price
        print(f"Total Price is : {total}")


i1 = Item("Notebook", 50)
i2 = Item("Pen", 10)
i3 = Item("Bag", 500)

c1 = Cart([i1, i2, i3])
c1.print_details()
c1.calculate_total()
