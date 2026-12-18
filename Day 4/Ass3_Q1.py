#Q1. Write a function that takes two numbers 
# as parameters and returns their sum.


def sum(num1,num2):
    sum=num1+num2
    return sum
num1=int(input("Enter First Number: "))
num2=int(input("Enter Second Number: "))
result = sum(num1,num2)
print(f"Summation of {num1} and {num2} is: ",result)