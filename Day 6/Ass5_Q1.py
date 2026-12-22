#1.Student Information
#•Create a dictionary containing a student's name, age, roll number, and marks.
#•Display all the details.
#•Update the student's marks.
#•Add a new key called grade.

def fun1():
    e1 = {}
    
    # empty dictionary using dict()
    e1 = dict()
    
    #Create a person dictionary with key-value pairs
    person = {
            "Name" : "Ram",
            "Age" : 30,
            "Roll_no" : 22,
            "Marks" :50,
    }
    print("Person Details: ")
    print(f"Name : {person['Name']} ")
    print(f"Age : {person['Age']}")
    print(f"Roll_no : {person['Roll_no']} ")
    print(f"Marks : {person['Marks']}")

    person['Marks']=100
    print("-"*80)
    print(f"Person after updating Marks: ")
    print(f"Name : {person['Name']} ")
    print(f"Age : {person['Age']}")
    print(f"Roll_no : {person['Roll_no']} ")
    print(f"Marks : {person['Marks']}")

    person['Grade']="A"
    print("-"*80)
    print("Person Details After Adding Grade: ")
    print(f"Name : {person['Name']} ")
    print(f"Age : {person['Age']}")
    print(f"Roll_no : {person['Roll_no']} ")
    print(f"Marks : {person['Marks']}")
    print(f"Grade: {person['Grade']}")

fun1()