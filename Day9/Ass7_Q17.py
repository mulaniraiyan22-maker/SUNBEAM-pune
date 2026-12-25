#Q17. Given a list of strings, use filter() to remove empty strings.

def fun1():
    list1 = ["apple", "", "banana", "", "mango", ""]

    print(f"Original List is {list1}")

    check_empty = lambda s: s != ""
    filtered_words = list(filter(check_empty, list1))

    print(f"List without empty strings : {filtered_words}")

fun1()
