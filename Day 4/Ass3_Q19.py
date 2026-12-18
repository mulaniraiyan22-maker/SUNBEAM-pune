#Q19. Write a function that takes a string 
#and returns whether it is a palindrome.

def palindrome(str):
    if str == str[::-1]:
            return "Its a palindrome"
    else:
            return "Its NOT a palindrome"
str = str(input("Enter a String: "))
res=palindrome(str)
print(f"{res}")