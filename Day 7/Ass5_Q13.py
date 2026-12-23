#Q13.Use filter() to extract numbers greater than 50 from a list.

def fun1():
    list1=[12, 55, 30, 78, 50, 91, 44, 65]

    gt_50=lambda n:n > 50

    result_list=list(filter(gt_50,list1))
    print(f"List1 is {list1}")

    print(f"Numbers Greater Than 50 in {list1} is : {result_list}")
fun1()
