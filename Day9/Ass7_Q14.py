#Q14.Given a list of numbers, use filter() to extract numbers divisible by 3.

def fun1():
    list1=[1,2,3,4,5,6,7,8,9,10]
    print(f"List1 is {list1}")

    div=lambda n:n%3==0

    div_3=list(filter(div,list1))

    print(f"List1 Containing Only Even Numbers is {div_3}")
fun1()