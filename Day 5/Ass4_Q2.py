#Q2. Write a program to find the length of a list 
#without using len().

def fun2():
    count=0
    list1=[10,20,30,40,55,60]
    for i in list1:
        count=count+1
    print(f"Length of List is :{count}")
    return count
fun2()