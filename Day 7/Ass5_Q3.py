#Q3.Use map() to multiply each element of a list by 10.

def fun1():
    list1=[1,2,3,4,5,6,7,8,9,10]

    multi=lambda n:n*10

    new_list=list(map(multi,list1))

    print(f"New List is {new_list}")
fun1()