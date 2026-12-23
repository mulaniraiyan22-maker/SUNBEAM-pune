#Q5.Use map() to find the length of each string in a list of names.

def fun1():
    list1=["Aarav", "Riya", "Kabir", "Sneha", "Vikram"]

    name_len=lambda name:len(name)

    len_list=list(map(name_len,list1))

    print(f"Length of Each Name in List1 is : {len_list}")
fun1()
