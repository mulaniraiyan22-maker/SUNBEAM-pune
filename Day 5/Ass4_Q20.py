#Q20. Write a program to find the second largest element in a list.

list1 = [10, 5, 30, 15, 50]
list1.sort()
print(f"List After Sort is {list1}")
largest=list1[-2]
print(f"Second Largest Element From the List is {largest}")

