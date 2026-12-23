#Q4.Given a list of temperatures in Celsius, use map() to convert them to Fahrenheit.
#Formula: F = (C × 9/5) + 32

def fun1():
    list1=[1,2,3,4,5,6,7,8,9,10]

    to_fahr=lambda c:(c * 9/5) + 32

    fahr_list=list(map(to_fahr,list1))

    print(f"Fahrenheit Temperatures from List1 is : {fahr_list}")
fun1()
