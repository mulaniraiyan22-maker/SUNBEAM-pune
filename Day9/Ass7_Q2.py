#Q2.Given a list of integers, use map() to create a new list 
#containing the cube of each number.

def fun1():
    list1=[1,2,3,4,5,6,7,8,9,10]
    print(f"List1 is {list1}")

    sqr=lambda n:n**3

    cube_list1=list(map(sqr,list1))

    print(f"Square of List1 is {cube_list1}")
fun1()