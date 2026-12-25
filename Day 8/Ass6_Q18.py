#Q18. Create a class Employee with name and salary.
#Create a class Company that stores multiple employees.
#Add a method to display all employee details.

class Employee:
    def __init__(self, name, salary):
        self._name = name
        self._salary = salary

    def print_details(self):
        print(f"Employee Name is : {self._name}, Salary is : {self._salary}")


class Company:
    def __init__(self, employees):
        self._employees = employees

    def print_details(self):
        for e in self._employees:
            e.print_details()


e1 = Employee("AAA", 45000)
e2 = Employee("BBB", 52000)
e3 = Employee("CCC", 48000)

c1 = Company([e1, e2, e3])
c1.print_details()
