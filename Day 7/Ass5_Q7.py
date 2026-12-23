#Q7.Use map() to convert a list of strings to uppercase.

def fun1():
    list_of_strings = ['pune','mumbai','delhi','karad','satara']

    upper=lambda n:n.upper()

    upper_list=list(map(upper,list_of_strings))

    print(f"list in upper case is {upper_list}")
fun1()