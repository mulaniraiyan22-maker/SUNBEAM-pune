#Q8. Write a program to count positive 
#and negative numbers in a list.

def count_digits(num):
    pos_count=0
    neg_count=0

    for numbers in num:
        if numbers>0:
            pos_count+=1
        else:
            neg_count+=1
    return pos_count,neg_count

list1=[]
list1.append(11)
list1.append(1)
list1.append(-2)
list1.append(3)
list1.append(-5)
list1.append(-6)
print(f"List1={list1}")
positive,negative=count_digits(list1)
print(f"Count of Positive Numbers: ",positive)
print(f"Count of Positive Numbers: ",negative)