#Q3.Given a list of temperatures in Celsius, use map() to convert them into Fahrenheit.
#Formula: F = (C × 9/5) + 32

def fun1():
    list1=[1,2,3,4,5]
    print(f"List1 is {list1}")

    fahr=lambda n:(n*9/5)+32

    in_fahrenheit=list(map(fahr,list1))

    print(f"Temperature in Fahrenheit is {in_fahrenheit}")
fun1()