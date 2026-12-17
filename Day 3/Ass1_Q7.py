#7] Write a Python program to find given number is 
#positive ,negative or zero .

num=int(input("Enter a Number: "))
if num>0 :
    print(f"{num} is Positive Number")
elif num<0 :
    print(f"{num} is Negative Number")
else :
    print("Number is zero")