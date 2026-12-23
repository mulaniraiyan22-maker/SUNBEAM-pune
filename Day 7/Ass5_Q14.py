#Q14.Given a list of strings, use filter() to keep only strings with length greater than 4.

def fun1():
    list1=["cat", "apple", "dog", "banana", "sun", "mango", "kiwi"]

    len_gt_4=lambda s:len(s) > 4

    result_list=list(filter(len_gt_4,list1))
    print(f"List1 is {list1}")

    print(f"Strings with Length Greater Than 4 in {list1} is : {result_list}")
fun1()
