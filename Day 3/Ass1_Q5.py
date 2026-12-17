#5] Write a Python function to find the maximum of three numbers

num1=int(input("Enter First Number: "))
num2=int(input("Enter Second Number: "))
num3=int(input("Enter Third Number: "))

def maximum(num1,num2,num3) :
    if num1 >= num2 and num1 >= num3:
        print(f"{num1} is maximum")
    elif num2 >= num1 and num2 >= num3:
        print(f"{num2} is maximum")
    else:
        print(f"{num3} is maximum")

maximum(num1,num2,num3)