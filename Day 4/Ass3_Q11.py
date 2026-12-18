#Q11. Write a function that takes a number n 
#and returns the sum of numbers from 1 to n.

def sum_of_numbers(n):
    total=0
    for i in range(1,n+1,1):
        total += i
    return total
n=int(input("Enter a Number: "))
res=sum_of_numbers(n)
print(f"Sum of Numbers From 1 to {n} is {res}")  