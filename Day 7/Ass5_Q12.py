#Q12.Use filter() to create a list of odd numbers from a given list.

def fun1():
    list1=[1,2,3,4,5,6,7,8,9,10]

    odd=lambda n:n%2!=0

    odd_list=list(filter(odd,list1))
    print(f"List1 is {list1}")

    print(f"List of Odd Numbers From {list1} is {odd_list}")
fun1()