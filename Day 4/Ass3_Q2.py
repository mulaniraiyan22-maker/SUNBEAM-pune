#Q2. Write a function that takes a number as input 
#and returns whether the number is even or odd.

def even_odd(num):
    if num % 2 == 0:
       # print(f"{num} is a Even Number")
       return "even"
    else:
        # print(f"{num} is a Odd Number")
        return "odd"

num = (int(input("Enter First NUmber: ")))
res = even_odd(num)

print(f"{num} is: ",res)