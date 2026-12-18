#Q20. Write a function that takes two numbers 
#and an operator (+, -, *, /) and returns the calculated result.

def operator(num1,num2,op):
    if op=='+':
        return num1+num2
    elif op=='-':
        return num1-num2
    elif op=='*':
        return num1*num2
    else:
        return num1/num2
num1=float(input("Enter a Number1: "))
num2=float((input("Enter a Number2: ")))
op=input("Enter Operator(+,-,*,/): ")
result=operator(num1,num2,op)
print(f"result of {num1} {op} {num2} is {result}")