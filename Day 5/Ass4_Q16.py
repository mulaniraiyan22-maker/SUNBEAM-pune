#Q16. Write a program to find common elements between two lists.

list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]

for num in list1:
    if num in list2:
        print(num)
