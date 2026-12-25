#Q16. Given a list of strings, use filter() to keep only strings 
# with length greater than 4.

def fun1():
    words = ["cat", "apple", "dog", "banana", "mango", "hi"]

    print(f"Original List is {words}")

    check_len = lambda s: len(s) > 4
    filtered_words = list(filter(check_len, words))

    print(f"Strings with length greater than 4 : {filtered_words}")

fun1()
