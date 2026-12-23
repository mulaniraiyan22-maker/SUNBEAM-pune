#Q19.From a list of strings, use filter() to select strings longer than 3 characters, 
# then use map() to convert them to uppercase.

def fun1():
    list1=["cat", "apple", "dog", "mango", "sun", "kiwi", "hi"]

    len_gt_3=lambda s:len(s) > 3
    to_upper=lambda s:s.upper()

    filtered_list=list(filter(len_gt_3,list1))
    upper_list=list(map(to_upper,filtered_list))
    print(f"List1 is {list1}")

    print(f"Strings Longer Than 3 Characters In the List Are : {filtered_list}")

    print(f"Uppercase Strings Longer Than 3 Characters in List1 is : {upper_list}")
fun1()
