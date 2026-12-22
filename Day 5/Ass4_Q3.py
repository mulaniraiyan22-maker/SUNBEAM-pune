#Q3. Write a program to find the sum of all elements in a list.

def fun1():
    list1=[10,20,30,40]
    sum=0
    for i in list1:
        sum=sum+i
    print(f"Sum is: {sum}")
    return list1
    
fun1()