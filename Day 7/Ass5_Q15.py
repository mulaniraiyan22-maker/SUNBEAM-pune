#Q15.Use filter() to extract positive numbers from a list.

def fun1():
    list1=[-15, 0, 22, -4, 9, -31, 45, 7]

    is_pos=lambda n:n > 0

    result_list=list(filter(is_pos,list1))
    print(f"List1 is {list1}")

    print(f"Positive Numbers in List1 is : {result_list}")
fun1()
