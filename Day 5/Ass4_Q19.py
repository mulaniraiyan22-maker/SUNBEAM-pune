#Q19. Write a program to check whether a list is sorted in ascending order.

list1=[10,20,30,40,50]
print(f"List1 is {list1}")

if list1 == sorted(list1):
    print(f"Given List {list1} is sorted")
else:
    print(f"Given List {list1} is not sorted")