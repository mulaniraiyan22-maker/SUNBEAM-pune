#Q5.Create a class Student with name and marks.
#Add a method to display student details.

class Student:
    def __init__(self,name,marks):
        self._name=name
        self._marks=marks

    def print_details(self):
        print(f"Name Of Student : {self._name}")
        print(f"Marks Of Student : {self._marks}")

p1=Student("Raiyan",100)
p1.print_details()