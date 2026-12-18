#Q1. Write a function show_details() that
#accepts name, age, and city as arguments.
#Display all details.
#If age is less than 18, print "Minor".
#If age is between 18 and 59, print "Adult".
#If age is 60 or above, print "Senior Citizen".
#Convert the city name to uppercase before displaying it.

name=input("Enter Name: ")
age=int(input("Enter Age: "))
city=input("Enter City: ")
def show_details(name,age,city) :
    print("Name: ",name)
    print("Age: ",age)
    print("City: ",city.upper())
    if age<18 :
        print("Minor")
    elif age>=18 and age<=59 :
        print("Adult")
    elif age>=60 :
        print("Senior Citizen")
show_details(name,age,city)