#Q18. Write a program to remove duplicate elements from a list.

list1 = [10, 20, 20, 30, 40, 30, 50]
print(f"List1 is {list1}")

res = []
for num in list1:
    if num not in res:
        res.append(num)

print(f"List After Removing Duplicates is {res}")
