#Q10. Write a program to count the frequency of a given element in a list.

def search_num(list1, num):
    count = 0
    for key in list1:
        if key == num:
            count = count + 1
    return count


list1 = []
list1.append(10)
list1.append(20)
list1.append(30)
list1.append(40)
list1.append(10)
list1.append(10)

print(f"List 1 is : {list1}")

target = int(input("Enter Number to Search: "))
result = search_num(list1, target)
print(f"{target} appears in the list {result} times")
