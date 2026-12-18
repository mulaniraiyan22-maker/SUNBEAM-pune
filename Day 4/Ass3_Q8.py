#Q8. Write a function that takes marks as input and returns the grade:
#A for marks >= 90
#B for marks >= 75
#C for marks >= 50
#F otherwise

def grade(marks):
    if marks>=90:
        return "A Grade"
    elif marks>=75:
        return "B Grade"
    elif marks>=50:
        return "C Grade"
    else:
        return "F Grade"
marks=int(input("Enter a Marks: "))
res=grade(marks)
print(f"Student has {res}")