#Q19.From a list of numbers, use filter() to select numbers greater than 10, 
#then use map() to double them.

def fun1():
    list1 = [10, 11, 9, 12, 15]
    print(f"List1 is {list1}")

    gr = lambda n: n > 10
    greater_list = list(filter(gr, list1))
    print(f"Numbers greater than 10 : {greater_list}")

    double = lambda n: n * 2
    doubled_list = list(map(double, greater_list))
    print(f"Doubled Numbers : {doubled_list}")

fun1()
