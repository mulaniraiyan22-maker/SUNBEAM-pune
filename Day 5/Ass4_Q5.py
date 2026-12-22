#Q5. Write a program to find the smallest element in a list 
#without using min().

def min_element(num1,num2,num3):
    if num1<=num2 and num1<=num3:
        return num1
    elif num2<=num1 and num2<=num3:
        return num2
    else:
        return num3
num1=int(input("Enter First Number: "))
num2=int(input("Enter Second Number: "))
num3=int(input("Enter Third Number: "))
list1=[num1,num2,num3]
print(f"list1: {list1}")
result=min_element(num1,num2,num3)
print(f"{result} is minimum from the list")