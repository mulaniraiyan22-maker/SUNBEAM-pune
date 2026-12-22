#Q9. Write a program to check whether a given number exists in a list.

def search_num(num):
    list1=[]
    list1.append(10)
    list1.append(20)
    list1.append(30)
    list1.append(40)

    print(f"List 1 is : {list1}")

    for key in list1:
        if key==num:
            return "True"
    return "false"

target=int(input("Enter Number to Search: "))
result=search_num(target)
print(f"{result} ")