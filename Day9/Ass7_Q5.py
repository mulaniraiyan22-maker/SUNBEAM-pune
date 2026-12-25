#Q5.Given a list of integers, use map() to convert all numbers into strings.
def fun1():
    list1=[1,2,3,4,5]
    print(f"List1 is {list1}")

    str_l=lambda n:str(n)

    str_list=list(map(str_l,list1))

    print(f"String List is:{str_list}")
fun1()