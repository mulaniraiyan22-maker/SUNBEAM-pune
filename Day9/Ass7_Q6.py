#Q6.Given a list of strings, use map() to convert all strings to uppercase.

def fun1():
    list1=["pune","mumbai","karad","sangli"]
    print(f"List1 is {list1}")

    upper_case=lambda n:n.upper()

    upper_list=list(map(upper_case,list1))

    print(f"List1 in Upper Case is {upper_list}")
fun1()