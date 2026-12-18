#Q6. Write a function that takes a number and returns:
#"Positive" if the number is positive
#"Negative" if the number is negative
#"Zero" if the number is zero

def pos_neg_zero(num):
    if num>0:
        return "Positive"
    elif num<0:
        return "Negative"
    else:
        return "Zero"
num=int(input("Enter a Number: "))
res=pos_neg_zero(num)
print(f"{num} is a {res} Number")