#Q9. Write a function that takes age as input 
#and returns whether the person is eligible to vote.

def voting(age):
    if age>=18:
        return "Eligible for Voting"
    else:
        return "Not Eligible for Voting"
age=int(input("Enter Your Age: "))
res=voting(age)
print(f"Person is {res}")