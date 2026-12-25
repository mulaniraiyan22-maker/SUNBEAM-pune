#Q7.Given a list of names, use map() to return the length of each name.

def fun1():
    list1=["pune","sangli","satara","karad"]
    print(f"List1 is {list1}")

    length=lambda n:len(n)

    length_list=list(map(length,list1))

    print(f"Length of List1 is {length_list}")
fun1()