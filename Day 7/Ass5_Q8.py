#Q8.Use map() to add 5 to every element in a list.

def fun1():
    list1=[1,2,3,4,5,6,7,8,9,10]

    print(f"List 1 is {list1}")

    add=lambda n:n+5

    new_list=list(map(add,list1))

    print(f"NEw List is {new_list}")
fun1()