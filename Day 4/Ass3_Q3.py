#Q3. Write a function that takes a number 
#and returns its square and cube.

def sqaure_cube(num):
    square=num**2
    cube=num**3
    return square,cube
num=int(input("Enter a Number: "))
s,c=sqaure_cube(num)
print(f"Square of {num} is {s}")
print(f"cube of {num} is {c}")