#Q2. Write a function square() that 
#accepts a number as an argument and prints its square.

n=int(input("Enter a Number: "))
def square(n) :
    result=n**2
    print(f"Square of {n} is: ",result)
square(n)