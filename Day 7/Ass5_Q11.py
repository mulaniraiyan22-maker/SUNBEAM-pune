#Q11.Use filter() to create a list of even numbers from a given list.

def fun1():
    list1=[1,2,3,4,5,6,7,8,9,10]

    even=lambda n:n%2==0

    even_list=list(filter(even,list1))
    print(f"List1 is {list1}")

    print(f"List of Even Numbers From {list1} is {even_list}")
fun1()