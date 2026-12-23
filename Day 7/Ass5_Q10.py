#Q10.Given a list of prices, use map() to apply a 10% discount to each price.

def fun1():
    list1=[10.0,20.50,30.31,40.63,50.80]

    price=lambda n:(n+n*0.10)

    final_price=list(map(price,list1))

    print(f"List 1 is {list1}")

    print(f"List After 10% Discount is {final_price}")
fun1()