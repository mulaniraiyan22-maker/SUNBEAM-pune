#Q5. Write a function that takes three numbers and
#returns the largest number.

def largest_num(num1,num2,num3):
    if num1>=num2 and num1>=num3:
        return num1
    elif num2>=num1 and num2>=num3:
        return num2
    else:
        return num3
num1=int(input("Enter a First Number: "))
num2=int(input("Enter a Second Number: "))
num3=int(input("Enter a Third Number: "))
res=largest_num(num1,num2,num3)
print(f"Largest Number is {res}")
    