#10] The marks obtained by a student in 3 different subjects are input by the user. Your
#program should calculate the average of subjects and display the grade. The student
#gets a grade as per the following rules:
#Average Grade
#90-100 A
#80-89 B
#70-79 C
#60-69 D
#0-59 F

marks1=int(input("Enter Marks of Subject 1: "))
marks2=int(input("Enter Marks of Subject 2: "))
marks3=int(input("Enter Marks of Subject 3: "))

avg=(marks1+marks2+marks3)/3
if avg>=90 and avg<=100 :
    print("A Grade")
elif avg>=80 and avg<=89 :
    print("B Grade")
elif avg>=70 and avg<=79 :
    print("C Grade")
elif avg>=60 and avg<=69 :
    print("D Grade")
elif avg>=0 and avg<=59 :
    print("F Grade")