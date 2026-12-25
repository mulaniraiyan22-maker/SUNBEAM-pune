#Q15.Given a list of numbers, use filter() to extract negative numbers.

def fun1():
    list1=[-1,2,0,8,-80,3]
    print(f"List1 is {list1}")

    neg=lambda n:n<0

    neg_list=list(filter(neg,list1))

    print(f"List1 Containing Only Negative Numbers is {neg_list}")
fun1()