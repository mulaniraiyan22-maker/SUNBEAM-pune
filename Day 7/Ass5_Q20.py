#Q20.Given a list of numbers, use filter() to select numbers greater than 10, 
# then use map() to double them.

def fun1():
    list1=[4, 12, 7, 15, 10, 25, 3, 18]

    gt_10=lambda n:n > 10
    double=lambda n:n * 2

    filtered_list=list(filter(gt_10,list1))
    doubled_list=list(map(double,filtered_list))
    print(f"List1 is {list1}")

    print(f"Numbers Greater Than 10 In the List Are : {filtered_list}")

    print(f"Doubled Numbers Greater Than 10 in List1 is : {doubled_list}")
fun1()
