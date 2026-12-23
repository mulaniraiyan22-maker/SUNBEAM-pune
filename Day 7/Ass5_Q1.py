#Q1.Use map() to create a new list containing the square of each number from a given list.

def fun1():
    list1=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    sqr=lambda n:n**2

    sqr_list=list(map(sqr,list1))

    print(f"Square of Each Number in List1 is : {sqr_list}")
fun1()