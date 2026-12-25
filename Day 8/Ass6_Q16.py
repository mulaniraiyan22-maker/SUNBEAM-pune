#Q16.Create a class Student with name.
#Create a class Classroom that stores a list of students.
#Add a method to display all student names.

class Student:
    def __init__(self, name):
        self._name = name

    def print_details(self):
        print(f"Student Name is : {self._name}")


class Classroom:
    def __init__(self, students):
        self._students = students

    def print_details(self):
        for s in self._students:
            s.print_details()


s1 = Student("Aarav")
s2 = Student("Riya")
s3 = Student("Kabir")

c1 = Classroom([s1, s2, s3])
c1.print_details()
