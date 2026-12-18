#Q14. Write a function that takes a number 
#and returns the reverse of the number.

def reverse(n):
    reverse=0
    while n>0:
        digit=n%10
        reverse=reverse*10+digit
        n=n//10
    return reverse
num=int(input("Enter number : "))
print(f"Reverse number is : {reverse(num)}")