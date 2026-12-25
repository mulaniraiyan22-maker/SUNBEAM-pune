#Q13.Given a list of numbers, use filter() to extract numbers greater than 50.

def fun1():
    list1=[10,65,40,31,55,75,5]
    print(f"List1 is {list1}")

    greater=lambda n:n>50

    gr_50=list(filter(greater,list1))

    print(f"List Containing Numbers Greater Than 50 is {gr_50}")
fun1()