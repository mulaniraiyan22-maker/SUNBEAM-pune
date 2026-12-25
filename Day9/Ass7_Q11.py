#Q11.Given a list of integers, use filter() to extract all even numbers.

def fun1():
    list1=[1,2,3,4,5,6,7,8,9,10]
    print(f"List1 is {list1}")

    even=lambda n:n%2==0

    even_list=list(filter(even,list1))

    print(f"List1 Containing Only Even Numbers is {even_list}")
fun1()