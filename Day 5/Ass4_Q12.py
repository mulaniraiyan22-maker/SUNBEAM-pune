#Q12. Write a program to create a new list containing only numbers greater than 10.

def greater_10(list1):
    new_list=[]
    for number in list1:
        if number > 10:
            new_list.append(number)
    return new_list


list1 = []
for i in range(5):
    num = int(input("Enter a number: "))
    list1.append(num)

print(f"List 1 is : {list1}")
result=greater_10(list1)
print(f"new list containing only numbers greater than 10 : {result}")