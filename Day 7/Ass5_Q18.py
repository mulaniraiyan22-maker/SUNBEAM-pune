#Q18.From a list of numbers, use filter() to select even numbers, 
# then use map() to square them.

def fun1():
    list1=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    is_even=lambda n:n % 2 == 0
    sqr=lambda n:n**2

    even_list=list(filter(is_even,list1))
    sqr_list=list(map(sqr,even_list))
    print(f"List1 is {list1}")

    print(f"Even Numbers In the List Are : {even_list}")

    print(f"Squares of Even Numbers in List1 is : {sqr_list}")
fun1()
