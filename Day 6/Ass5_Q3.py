#3.Student Marks Management System
#•Store student names and their marks in a dictionary.
#•Add new students.
#•Search for a student.
#•Update marks.
#•Delete a student.
#•Display the topper.

def fun1():
    e1 = {}
    
    # empty dictionary using dict()
    e1 = dict()
    
    #Create a person dictionary with key-value pairs
    student = {
            "Raiyan" : 50,
            "Manthan" : 70,
            "Ravi" : 30,
            "vishal" :10,
    }
    print("Student Details: ")
    for name in student:
        print(f"{name} : {student[name]}")

    student['Abhi']=40
    student['More']=60
    student['Shreyash']=70
    student['Shlok']=80

    print("-"*80)
    print("Student Details After Adding New Students: ")
    for name in student:
        print(f"{name} : {student[name]}")

    print("-"*80)

    search_name=input("Enter Name of the Student To Search : ")

    if search_name in student:
            print(f"{search_name} is found in the list with marks {student[search_name]}")
    else:
         print(f"{search_name} is not found in the list")

    student['Raiyan']=100
    student['Manthan']=96
    student['Ravi']=95
    student['vishal']=94
    student['Abhi']=92
    student['More']=90
    student['Shreyash']=80
    student['Shlok']=88

    print("-"*80)
    print("Student Details After Updating Marks: ")
    for name in student:
            print(f"{name} : {student[name]}")

    print("-"*80)
    delete_name = input("Enter student name to delete: ")
    if delete_name in student:
        del student[delete_name]
        print(f"{delete_name} is deleted")
    else:
        print(f"{delete_name} is not found")

    print("-"*80)
    print(f"Updated Student Deatils After Deleting {delete_name}")
    for name in student:
                print(f"{name} : {student[name]}")

    top_marks = max(student.values())
    for name in student:
        if student[name] == top_marks:
            print(f"Topper is {name} : {student[name]}")
            
fun1()