#Q3. Write a function student_result(name, marks) that 
# accepts student name and marks and
#prints whether the student has passed. 
# Consider marks ≥ 40 as passing.

name=input("Enter a Student Name: ")
marks=int(input(f"Enter a Marks of a {name}: "))
def student_result(name,marks) :
    if marks>=40 :
        print(f"{name} has passed")
    else :
        print(f"{name} has not passed")
student_result(name,marks)