#Q9.Create a class Counter with a value starting at 0.
#Add methods to:
#increment
#decrement
#display value

class Counter:
    def __init__(self,value):
        self._value = value

    def print_details(self):
        print(f"Current Value is : {self._value}")

    def increment(self):
        self._value = self._value + 1

    def decrement(self):
        self._value = self._value - 1


c1 = Counter(0)
c1.print_details()
c1.increment()
c1.print_details()
c1.decrement()
c1.print_details()