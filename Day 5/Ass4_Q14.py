#Q14. Write a program to copy elements from one list to another using a loop.

def copy_elements(list1):
    print(f"List 1 : {list1}")

    new_list = []
    for i in list1:
        new_list.append(i)
    return new_list

list1 = [10, 20, 30, 40, 50]
result = copy_elements(list1)
print(f"Copied List is {result}")
