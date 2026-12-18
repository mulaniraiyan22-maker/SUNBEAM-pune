#Q4. Employee Salary Calculator
#Write a function calculate_salary() without any parameters.
#Inside the function:
#Store basic salary, HRA, and DA in variables.
#Calculate:
#HRA = 20% of basic salary
#DA = 10% of basic salary
#Gross Salary = Basic + HRA + DA
#If gross salary is greater than ₹50,000,calculate a bonus of 5%.
#Otherwise, bonus is 2%.
#Print the basic salary, gross salary, bonus, and final salary.

def calculate_salary():
    basic_salary=float(input("Enter a Basic Salary: "))
    hra=basic_salary*20/100
    da=basic_salary*10/100
    gross_salary=basic_salary+hra+da
    if gross_salary>50000:
        bonus=gross_salary*5/100
    else:
        bonus=gross_salary*2/100
    final_salary=gross_salary+bonus
    print("Basic Salary: ",basic_salary)
    print("Gross Salary: ",gross_salary)
    print("Bonus: ",bonus)
    print("final_salary: ",final_salary)
calculate_salary()