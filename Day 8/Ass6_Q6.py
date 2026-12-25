#Q6.Create a class Calculator with methods:
#add(a, b)
#subtract(a, b)
#multiply(a, b)
#divide(a, b)

class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def print_details(self):
        print(f"a : {self.a}")
        print(f"b : {self.b}")

    def add(self):
        return self.a + self.b

    def subtract(self):
        return self.a - self.b

    def multiply(self):
        return self.a * self.b

    def divide(self):
        if self.b == 0:
            return "Cannot divide by zero"
        return self.a / self.b


calc = Calculator(10, 5)
calc.print_details()
print(f"Add : {calc.add()}")
print(f"Subtract : {calc.subtract()}")
print(f"Multiply : {calc.multiply()}")
print(f"Divide : {calc.divide()}")
