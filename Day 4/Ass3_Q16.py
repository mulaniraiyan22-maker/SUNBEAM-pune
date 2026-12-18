#Q16. Write a function that takes a list of numbers 
#and returns the sum of all even numbers.

def sum_even(n):
    total=0
    for i in range(0,n+1,1):
        if i%2==0:
                total += i
    return total
n=int(input("Enter a Number: "))
res=sum_even(n)
print(f"Sum of Even Numbers Upto {n} is {res}")