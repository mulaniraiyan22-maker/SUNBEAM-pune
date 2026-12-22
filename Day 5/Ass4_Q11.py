#Q11. Write a program to create a new list containing only even numbers 
# from an existing list.

def even_num(list1):
    new_list=[]
    for number in list1:
        if number %2 == 0:
            new_list.append(number)
    return new_list


list1 = []
for i in range(5):
    num = int(input("Enter a number: "))
    list1.append(num)

print(f"List 1 is : {list1}")
new_list=even_num(list1)
print(f"new list containing only even numbers: {new_list}")