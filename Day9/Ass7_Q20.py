#Q20.From a list of strings, use filter() to select strings longer than 3 characters, 
# then use map() to convert them to lowercase.

def fun1():
    words = ["CAT", "APPLE", "DOG", "BANANA", "MANGO"]

    print(f"Original List is {words}")

    check_len = lambda s: len(s) > 3
    filtered_words = list(filter(check_len, words))

    print(f"Strings with length greater than 3 : {filtered_words}")

    lower=lambda n:n.lower()

    lower_case=list(map(lower,filtered_words))

    print(f"String in Lower Case is {lower_case}")
fun1()