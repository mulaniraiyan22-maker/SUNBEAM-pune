#Q15. Write a program to remove all occurrences of a given element from a list.
list1 = [10,20,30,40,10,10]
key=10
result=[]
for n in list1:
    if n != key:
        result.append(n)

print("Result:",result)




#print(f"List 1 is : {list1}")

#target = int(input("Enter Number to Search: "))
#result = search_num(list1, target)
#print(f"List after Removing occurence of element {target} is {result}")