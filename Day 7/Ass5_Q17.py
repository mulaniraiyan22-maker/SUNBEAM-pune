#Q17.Given a list of numbers, use filter() to keep only multiples of 5.

def fun1():
    list1=[3, 5, 12, 15, 20, 22, 35, 41]

    mult_of_5=lambda n:n % 5 == 0

    result_list=list(filter(mult_of_5,list1))
    print(f"List1 is {list1}")

    print(f"Multiples of 5 in List1 is : {result_list}")
fun1()
