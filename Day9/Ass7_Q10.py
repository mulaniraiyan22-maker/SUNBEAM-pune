#Q10.Given a list of numbers, use map() to return a list 
# where each number is multiplied by 5.

def fun1():
    list1=[1,2,3,4,5]
    print(f"List1 is {list1}")

    multi=lambda n:n*5

    multi_list1=list(map(multi,list1))

    print(f"List1 After Multiplication With 5 is {multi_list1}")
fun1()