#Q11.Given a list of integers, use filter() to extract all odd numbers.

def fun1():
    list1=[1,2,3,4,5,6,7,8,9,10]
    print(f"List1 is {list1}")

    odd=lambda n:n%2!=0

    odd_list=list(filter(odd,list1))

    print(f"List1 Containing Only Even Numbers is {odd_list}")
fun1()