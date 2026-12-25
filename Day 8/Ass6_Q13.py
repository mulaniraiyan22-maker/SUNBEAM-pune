#Q13.Create a class Address with city and state.
#Create a class Person that has an Address object.
#Display person and address details.

class Address:
    def __init__(self, city, state):
        self._city = city
        self._state = state

    def print_details(self):
        print(f"City Name is : {self._city}")
        print(f"State Name is : {self._state}")


class Person:
    def __init__(self, name, address):
        self._name = name
        self._address = address

    def display_details(self):
        print(f"Person Name : {self._name}")
        self._address.print_details()


a1 = Address("Sangli", "Maharashtra")
b1 = Person("Raiyan", a1)
b1.display_details()
