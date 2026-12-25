#Q18.From a list of integers, use filter() to select even numbers, 
# then use map() to square them.

#Q18. From a list of integers, use filter() to select even numbers,
# then use map() to square them.

def fun1():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8]

    print(f"Original List is {numbers}")

    check_even = lambda n: n % 2 == 0
    even_numbers = list(filter(check_even, numbers))

    print(f"Even Numbers List is {even_numbers}")

    square = lambda n: n * n
    squared_numbers = list(map(square, even_numbers))

    print(f"Squared Even Numbers List is {squared_numbers}")

fun1()
