#Q4.Given a list of prices, use map() to increase each price by 10%.

def fun1():
    list1=[10,20,30,40,50]
    print(f"List1 is {list1}")

    price=lambda n:n+(n*0.10)

    inc_price=list(map(price,list1))

    print(f"Increased Price List is {inc_price}")
fun1()