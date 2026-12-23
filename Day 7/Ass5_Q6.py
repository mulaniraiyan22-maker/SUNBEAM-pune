#Q6.Given two lists of numbers, use map() to create a new list containing 
#the sum of corresponding elements.

def fun1():
    list1=[1,2,3,4,5]
    list2=[5,4,3,2,1]

    add=lambda n1,n2:n1+n2

    new_list=list(map(add,list1,list2))

    print(f"List1 is {list1}")
    print(f"List 2 is {list2}")
    print(f"New List is {new_list}")
fun1()