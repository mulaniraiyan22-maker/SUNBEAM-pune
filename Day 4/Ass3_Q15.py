#Q15. Write a function that takes a number 
#and returns whether it is a palindrome.

def palindrome(num):
    if num == num[::-1]:
            return "Its a palindrome"
    else:
            return "Its NOT a palindrome"
num = input("Enter a Number: ")
res=palindrome(num)
print(f"{res}")