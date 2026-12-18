#Q18. Write a function that takes a string 
#and returns the count of vowels in the string.

def count_vowels(str):
    string = str
    count = 0

    for i in str:
        if i=='a'or i=='e'or i=='i'or i=='o'or i=='u':
            count += 1

    return count

string = str(input("Enter a string: "))
print("Number of vowels:", count_vowels(string))