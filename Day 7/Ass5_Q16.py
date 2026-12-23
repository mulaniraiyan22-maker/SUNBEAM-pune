#Q16.Use filter() to remove empty strings from a list.

def fun1():
    list1=["apple", "", "banana", "", "mango", "kiwi", ""]

    not_empty=lambda s:s != ""

    result_list=list(filter(not_empty,list1))
    print(f"List1 is {list1}")

    print(f"Non-Empty Strings in List1 is : {result_list}")
fun1()
