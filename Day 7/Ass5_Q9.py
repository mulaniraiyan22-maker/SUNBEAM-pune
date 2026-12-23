#Q9.Use map() to calculate the cube of each number in a list.

def fun1():
    list1=[1,2,3,4,5,6,7,8,9,10]

    cube=lambda n:n**3

    cube_list=list(map(cube,list1))
    print(f"List 1 is {list1}")

    print(f"Cube of Each Element in the List is {cube_list}")
fun1()