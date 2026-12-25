#Q15.Create a class Teacher with name.
#Create a class Course that is associated with a Teacher.
#Display course and teacher details.

class Teacher:
    def __init__(self, name):
        self._name = name

    def print_details(self):
        print(f"Name of the Teacher  is : {self._name}")


class Course:
    def __init__(self,division, course,teacher):
        self._division = division
        self._course = course
        self._teacher = teacher

    def display_details(self):
        print(f"Division  is : {self._division}")
        print(f"Course Name is : {self._course}")
        self._teacher.print_details()


b1 = Teacher("Ravindra Parit")
m1 = Course("B", "Mathematics", b1)
m1.display_details()
